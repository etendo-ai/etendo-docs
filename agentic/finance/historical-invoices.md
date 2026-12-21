# Bulk import of historical invoices (initial load)

## Overview

Etendo has no CSV or Excel importer for sales or purchase invoices, and no invoice import window. The bulk route for loading historical invoices (initial load, migration from another system) is `etendo_batch` over MCP, or `POST /sws/neo/batch` over REST: it creates invoice headers and lines in bulk. `etendo_batch` creates records only (drafts); completing each invoice is a separate step.

Also searched as: invoice import, bulk import, initial load, historical invoices, importar facturas, carga inicial.

What does exist, and is not an invoice importer:

- Line imports between orders, shipments and invoices: they copy lines into a document that already exists. They do not create invoice headers.
- Bank statement import (CSV), covered in [Bank reconciliation](./bank-reconciliation.md).

This guide covers how to load many invoices with `etendo_batch`, how the document number (`documentNo`) behaves, and what happens when an invoice date falls in a closed accounting period. It is written for sales (`sales-invoice`) and purchase (`purchase-invoice`) invoices.

## Prerequisites

- The Etendo MCP server is configured in your client. See [MCP setup](../mcp/index.md).
- The token has write scope (`etendo:write` or `etendo:*`).
- The role can create sales or purchase invoices.
- The user is available to decide on closed accounting periods and on fiscal reporting (see "Closed accounting periods" and "Fiscal and accounting effects").

## Configuration

1. Check that `etendo_batch` is in the tool list. If it is not, create one record per `etendo_create` call (invoice header first, then each line with `parentId`; see [MCP guide](../mcp/index.md)). `POST /sws/neo/batch` is the route for integrations that do not go through MCP.
2. Read the required fields. Take the required list from the schema, never from the examples in this guide:

   ```json
   { "tool": "etendo_schema", "arguments": { "spec": "sales-invoice", "entity": "header", "view": "create" } }
   ```

   Repeat for entity `lines`, and for `purchase-invoice` if you load supplier invoices.
3. Collect the IDs that every invoice reuses (organization, `transactionDocument`, `priceList`, `paymentTerms`, `currency`) with `etendo_selectors` and `etendo_list`.
4. Look up existing business partners, products and taxes with `etendo_list` / `etendo_selectors`. Add create ops to the batch only for records that do not exist yet.
5. List the distinct accounting periods that the invoice dates fall in. Check with `etendo_list` on spec `open-close-period-control`, entity `periodControl`, filters `{ "startingDate": { "lte": "<date>" }, "endingDate": { "gte": "<date>" } }`, that each period is open: its status is `O` when open (read the exact field name with `etendo_schema("open-close-period-control", "periodControl", view: "full")`). Report the closed ones to the user before loading. See "Closed accounting periods".

## Available capabilities

| Tool / endpoint | Use in a historical load |
|-----------------|--------------------------|
| `etendo_schema` | Read required and read-only fields of `header` and `lines` with `view: "create"` |
| `etendo_selectors` | Resolve `transactionDocument`, `priceList`, `paymentTerms`, `businessPartner`, `product`, `tax` |
| `etendo_batch` | Create invoice headers and lines. Parameters: `operations[]` (`id`, `spec`, `entity`, `parentRef`, `body` with `$ref:<opId>` values), `onlyReturnIds`, `skipRedundantCallouts`, `async` |
| `etendo_job_status` | Follow an asynchronous batch job (versions with job support) |
| `etendo_job_cancel` | Stop an asynchronous batch job before its next row (versions with job support) |
| `etendo_action` `documentAction` | Complete each invoice (`docAction: "CO"`) |
| `etendo_action` on `open-close-period-control` / `periodControl` / `openClose` | Open or close an accounting period. Only with the user's consent |
| `POST /sws/neo/batch` | REST batch endpoint for integrations that do not go through MCP. It accepts the same `onlyReturnIds` and `skipRedundantCallouts` options. MCP agents use `etendo_batch` |

`etendo_batch` parameters:

| Parameter | Meaning |
|-----------|---------|
| `operations` | Ordered list of create operations. There is no update or delete operation |
| `parentRef` | Id of an earlier op whose record becomes this op's parent (for example a line's invoice) |
| `onlyReturnIds` | Optional, default `false`. Bulk-write hint: creates skip decorating the echoed record |
| `skipRedundantCallouts` | Optional, default `false`. Bulk-write hint for many similar creates. The server may ignore it |
| `async` | On versions with job support, default `true`: the call returns `{ jobId, state: "QUEUED", totalRows, totalOps }` and a background job commits row by row. A row is an op plus everything it references through `parentRef` / `$ref`. `async: false` runs one atomic transaction and waits. Omit `async` on versions without job support, where the batch is always one atomic transaction |

Each invoice (header op plus its `parentRef` lines) is one row of an asynchronous job: it commits or fails as a unit, and different invoices are independent.

### Document numbers (`documentNo`)

<!-- follow-up: Review accounting and fiscal guidance for historical invoice loads -->
<!-- The follow-up above covers this section, "Closed accounting periods" and "Fiscal and accounting effects". -->

`documentNo` is read-only on the `header` entity of `sales-invoice` and `purchase-invoice`. It does not appear in `etendo_schema(..., view: "create")`, and sending it is refused. The number is assigned by the sequence of the document type (`transactionDocument`). You cannot set a historical number through the API.

To keep the original number, store it in another field:

- `orderReference`: on a purchase invoice only, the supplier's invoice number. Maximum 20 characters. The `sales-invoice` header has no `orderReference` field: sending it there is refused.
- `description`: free text, on sales and purchase invoices. The only place for the original number of a sales invoice.

A dedicated document type with its own sequence for the historical load is an option, not a recommendation. The user decides. A separate invoice series for sales invoices can have fiscal effects (for example SII or VERI*FACTU numbering). The user sets that document type up in the Etendo UI; the agent only selects it with `etendo_selectors` on `transactionDocument`. This guide does not claim that a sequence can reproduce arbitrary historical numbers.

### Closed accounting periods

Completing an invoice dated in an accounting period that is not open is refused with `PeriodNotAvailable` (or `PeriodNotValid`). The answer carries a `period` object naming the document's `accountingDate` and the period (id, name, status), or `exists: false` when no period covers the date.

Creating the draft invoices does not check the period. The check happens on completion.

Rules:

- Never open or close a period on your own. Opening or closing a period is the user's decision. Ask first.
- If the user does not want to open the period, offer a date in an open period, or leave the invoices as drafts (not completed).

If the user agrees to open a period:

1. Find the period (see Configuration, step 5). Its `id` is the period id.
2. Open it:

   ```json
   {
     "tool": "etendo_action",
     "arguments": {
       "spec": "open-close-period-control",
       "entity": "periodControl",
       "id": "<period id>",
       "action": "openClose",
       "parameters": { "openClose": "O" }
     }
   }
   ```

3. Complete the invoices.
4. Ask the user whether to close the period again. Only if they agree, send the same call with `"openClose": "C"` (close; it can be reopened later).

`openClose` accepts `O` (open), `C` (close, can be reopened later) and `P` (close permanently, can never be reopened). Never send `P` on your own initiative.

### Fiscal and accounting effects

Completing a historical invoice, sales or purchase, may have fiscal reporting effects in organizations that have SII, VERI*FACTU or TicketBAI configured. Ask the user how the historical invoices were already reported before completing them. If they were reported by another system, leave the invoices as drafts until the user decides. This guide does not state which of those systems applies to which invoice type.

## End-to-end usage example

Load two historical sales invoices, follow the job, then complete them. Take the required fields from `etendo_schema(..., view: "create")`; the example shows only some of them. Replace every `<placeholder>`.

### 1. Create the invoices

```json
{
  "tool": "etendo_batch",
  "arguments": {
    "onlyReturnIds": true,
    "skipRedundantCallouts": true,
    "operations": [
      {
        "id": "inv1",
        "spec": "sales-invoice",
        "entity": "header",
        "body": {
          "transactionDocument": "<sales invoice document type id>",
          "businessPartner": "<customer id>",
          "partnerAddress": "<customer address id>",
          "priceList": "<price list id>",
          "paymentTerms": "<payment term id>",
          "currency": "<currency id>",
          "invoiceDate": "2024-03-15",
          "accountingDate": "2024-03-15",
          "description": "Historical invoice OLD-2024-0315"
        }
      },
      {
        "id": "inv1-l1",
        "spec": "sales-invoice",
        "entity": "lines",
        "parentRef": "inv1",
        "body": {
          "product": "<product id>",
          "invoicedQuantity": 3,
          "unitPrice": 25.0,
          "tax": "<tax id>"
        }
      },
      {
        "id": "inv2",
        "spec": "sales-invoice",
        "entity": "header",
        "body": {
          "transactionDocument": "<sales invoice document type id>",
          "businessPartner": "<customer id>",
          "partnerAddress": "<customer address id>",
          "priceList": "<price list id>",
          "paymentTerms": "<payment term id>",
          "currency": "<currency id>",
          "invoiceDate": "2024-03-20",
          "accountingDate": "2024-03-20",
          "description": "Historical invoice OLD-2024-0320"
        }
      },
      {
        "id": "inv2-l1",
        "spec": "sales-invoice",
        "entity": "lines",
        "parentRef": "inv2",
        "body": {
          "product": "<product id>",
          "invoicedQuantity": 1,
          "unitPrice": 100.0,
          "tax": "<tax id>"
        }
      }
    ]
  }
}
```

On versions with job support the answer is immediate:

```json
{ "jobId": "<job id>", "state": "QUEUED", "totalRows": 2, "totalOps": 4 }
```

### 2. Follow the job

Poll every few seconds until `done` is `true`:

```json
{ "tool": "etendo_job_status", "arguments": { "jobId": "<job id>" } }
```

The answer has `state`, `done`, `totalRows`, `processedRows`, `committedRows`, `failedRows` and `rows[]`. Each row has `index`, `ids`, `committed`, `operations` (`id`, `ok`, `recordId`) or `failedAt`, `error` and `safeToResend`.

| `state` | Meaning |
|---------|---------|
| `QUEUED`, `RUNNING` | Not finished. Keep polling |
| `SUCCEEDED` | Every row committed. Read each invoice header `recordId` from `rows[].operations` |
| `PARTIAL` | Some rows were rejected. Fix the cause and resend only rows with `committed: false` and `safeToResend: true` |
| `FAILED`, `CANCELLED` | Read `rows[]` and `error` |
| `INTERRUPTED` | The server running the job stopped. Listed rows are final. Rows not listed may or may not exist: look them up before resending |

### 3. Complete each invoice

Only after the user agreed (see "Closed accounting periods" and "Fiscal and accounting effects"):

```json
{
  "tool": "etendo_action",
  "arguments": {
    "spec": "sales-invoice",
    "entity": "header",
    "id": "<invoice header recordId>",
    "action": "documentAction",
    "parameters": { "docAction": "CO" }
  }
}
```

Read `documentNo` back with `etendo_get` if the user needs the assigned number.

### Purchase invoices

The flow is the same with `spec: "purchase-invoice"`. Put the supplier's invoice number in `orderReference` (maximum 20 characters):

```json
{
  "tool": "etendo_batch",
  "arguments": {
    "operations": [
      {
        "id": "pinv1",
        "spec": "purchase-invoice",
        "entity": "header",
        "body": {
          "transactionDocument": "<purchase invoice document type id>",
          "businessPartner": "<vendor id>",
          "partnerAddress": "<vendor address id>",
          "priceList": "<price list id>",
          "paymentTerms": "<payment term id>",
          "currency": "<currency id>",
          "invoiceDate": "2024-02-10",
          "accountingDate": "2024-02-10",
          "orderReference": "<supplier invoice number>"
        }
      },
      {
        "id": "pinv1-l1",
        "spec": "purchase-invoice",
        "entity": "lines",
        "parentRef": "pinv1",
        "body": {
          "product": "<product id>",
          "invoicedQuantity": 10,
          "unitPrice": 4.5,
          "tax": "<tax id>"
        }
      }
    ]
  }
}
```

### Small all-or-nothing batch

For a small batch that must commit or roll back as one unit, add `"async": false` on versions with job support. The answer is then `{ "committed": true, "operations": [ { "id", "ok": true, "recordId" } ] }`, or `committed: false` with `failedAt`, `atomic`, `persisted` and `error`.

## Error handling

| Symptom | Cause | What to do |
|---------|-------|------------|
| `PeriodNotAvailable` / `PeriodNotValid` on completion | The invoice date falls in a period that is not open | Ask the user. Offer a date in an open period, leave the invoice as a draft, or open the period with the user's consent (see "Closed accounting periods") |
| Refusal when sending `documentNo` | `documentNo` is read-only | Remove it from `body`. Store the original number in `description` (sales or purchase) or `orderReference` (purchase only) |
| Job `state: "PARTIAL"` | Some rows were rejected; the others committed | Read `rows[]`. Resend only rows with `committed: false` and `safeToResend: true`. Do not resend committed rows: that duplicates the invoices |
| Row with `safeToResend: false` | The row has `atomic: false` or no outcome, so records may exist | Look up the records in its `persisted` list (or search by the original number: `description` on sales invoices, `orderReference` on purchase invoices) before resending |
| Job `state: "INTERRUPTED"` | The server running the job stopped | Look up rows that are not listed (by the original number: `description` on sales invoices, `orderReference` on purchase invoices) before resending |
| `async: false` failure, `error.error` = `validation_error` | A field is missing, invalid or read-only | Use `failedAt` to find the op and `error.detail` to fix it, then retry the whole batch if `atomic: true` |
| `async: false` failure, `error.error` = `not_found` | A referenced record (partner, product, tax, document type) does not exist | Look it up with `etendo_selectors` or create it in the same batch |
| `async: false` failure with `atomic: false` | An op triggered an Etendo process that committed internally | Read `persisted`. Delete or reuse those records before retrying; a plain retry duplicates them |
| Error about `orderReference` on a purchase invoice | The value is longer than 20 characters | Shorten it, or store the full number in `description` |
| `field_not_allowed` on `orderReference` in a sales invoice | The `sales-invoice` header has no `orderReference` field | Remove it from `body` and store the original number in `description` |
| `etendo_batch` not in the tool list | The tool is not published on this server | Use one `etendo_create` per record (header first, then lines with `parentId`) |

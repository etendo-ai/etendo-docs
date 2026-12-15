# Bank connection

## Overview

This guide documents the **bank connection** of a financial account in Etendo: the PSD2 link between an account and its bank that feeds bank statements automatically. It tells an agent what state an account can be in, what to answer when a user asks to sync, connect, reconnect or pay by bank, and which actions are available.

**The bank connection is offered only for Bank and Card accounts whose Country (País) is Spain; the Etendo UI hides the "Conectar banco" option otherwise.**

**An agent never connects, reconnects or re-authorizes a bank connection, and never starts a bank-initiated payment.** Those steps need the account holder to authenticate at the bank (strong customer authentication, SCA), which only a person can do, in the Etendo UI. What the agent can do:

- Find out the state of an account's bank connection and the exact steps the user must follow (`bankConnectionGuide`).
- Import the new bank movements of a connected account (`syncBank`) and follow a running sync (`bankSyncStatus`).
- Disconnect an account from its bank, softly (`disconnectBank`) or permanently after the user confirms (`deleteBankConnection`).

When a user asks the agent to connect, reconnect, sync or pay by bank an account that has no live connection, call `bankConnectionGuide`, relay its `message` and `nextStep`, and give the user the `windowUrl`. Do not invent steps.

### Connection states

`bankConnectionGuide` and `syncBank` report the state of the account with a stable `code`. The `code` is the identity to act on; `message` is prose for the user.

| State | `code` | Meaning | What the agent tells the user |
|-------|--------|---------|-------------------------------|
| Not connected | `BANK_NOT_CONNECTED` | A Bank or Card account whose country is Spain that was never linked to a bank | It has no bank connection. They must connect it in Etendo: **Tesorería > Cuentas**, **Conectar banco**, and log in at their bank. The agent cannot do it |
| Not available for the country | `BANK_CONNECTION_NOT_AVAILABLE_COUNTRY` | A Bank or Card account never connected (no bank link) whose country is not Spain or is empty. It blocks sync | The bank connection is only available for accounts in Spain. If the account is in Spain, they open **Editar cuenta**, set **País** to **España** and save, then use **⋮** > **Conectar banco**. The agent cannot do it |
| Disconnected, reconnectable | `BANK_DISCONNECTED_RECONNECTABLE` | The account was disconnected softly (`disconnectBank` or **Desconectar banco**) and keeps its bank link and history | Use **Reconectar** in the account's **⋮** menu; the history is kept. The agent cannot do it |
| Re-authorization required | `BANK_REAUTHORIZE_REQUIRED` | The account is connected and has an active connection, but it is stale: the last failed fetch is newer than the last successful one. It does not check consent expiry (an expired consent turns the account into `BANK_DISCONNECTED_RECONNECTABLE`) | Use **Reconectar** in the account's **⋮** menu and authenticate at the bank again. Sync is not refused, but it is likely to fail until then. The agent cannot do it |
| Unverified | `BANK_CONNECTION_UNVERIFIED` | The account says connected but its connection could not be found or read, or the state could not be read at all. It does not block sync | Say the connection could not be checked: do not claim it works or that it needs reconnecting. The user reviews it in **Tesorería > Cuentas**, **Editar cuenta** > **Conexión bancaria**, and contacts support if the problem persists |
| Connected | `BANK_CONNECTED` | The connection is live | Nothing to fix. `syncBank` imports new movements |
| Not applicable (cash) | `BANK_NOT_APPLICABLE_CASH` | A cash account (**Caja**) | It cannot be connected to a bank. Record its movements by hand with `createMovement` ([Treasury](./treasury.md#account-movements)) |

## Prerequisites

- The Etendo MCP server is reachable and authenticated (see [MCP setup](../mcp/index.md)).
- The token has write scope (`etendo:write` or `etendo:*`): `etendo_action` is only published to write-capable tokens.
- The current role can access the `financial-account` window and its bank connection (a role without it gets `403 Access denied to spec for current role`).
- The financial account id: find it with `etendo_list(spec: "financial-account", entity: "account", filters: { "name": "<account name>" })`.

## Configuration

No configuration beyond the base MCP server. Discover the bank connection actions once per session:

```json
{
  "tool": "etendo_schema",
  "arguments": { "spec": "financial-account", "entity": "account", "view": "actions", "action": "bankConnectionGuide" }
}
```

Every action below is called with `etendo_action(spec: "financial-account", entity: "account", id: <financialAccountId>, action: <name>, parameters: {})`. In every action, `id` is the **financial account** id. None takes parameters.

**Reading the answer.** An action that ran answers `{"response": {"data": {...}}, "success": true}` even when the business outcome is a refusal. Read the business result in `response.data.status` (and `response.data.code`), not in `success`.

## Available capabilities

### Actions

| Action | Kind | Answer |
|--------|------|--------|
| `bankConnectionGuide` | read | `state`, `code`, `accountName`, `message`, `windowUrl`, `docsTopic`, `agentCanConnect` (always `false`), `bankPaymentByAgent` (always `false`), `nextStep` |
| `syncBank` | write | `status` (`OK` \| `WARNING` \| `ERROR` \| `IN_PROGRESS`), `code`, `message`, `lastSyncDate`; when the sync asked the bank to refresh first, also `importedCount`, `refreshOutcome`, `nextRefreshInMinutes` |
| `bankSyncStatus` | read | `{inProgress, lastSyncDate, lastResult: {status: OK \| WARNING \| ERROR \| null, message, at}}`, without starting a sync |
| `disconnectBank` | write | `{disconnected, permanent, reconnectable}`. Soft and reversible |
| `deleteBankConnection` | write | `{disconnected, permanent, reconnectable}`. Permanent and irreversible |

### `bankConnectionGuide`

Call it **before** telling a user how to connect, reconnect, sync or pay by bank. It does not change anything and works for every account type.

- `state` and `code` are the values of the [states table](#connection-states).
- `message` is written for the user, with the account name and the menu option to use. Relay it.
- `windowUrl` is the direct link to the **Cuentas** window.
- `docsTopic` is `bank connection`: search the `docs` tool for that topic to read this guide.
- `agentCanConnect` and `bankPaymentByAgent` are always `false`.
- `nextStep` is the first thing the user must do.

### `syncBank` and `bankSyncStatus`

`syncBank` imports the account's new movements as bank statement lines, like the **Sincronizar movimientos bancarios** button. It runs synchronously and can take a while.

- On a **connected** account it answers `OK` or `WARNING`, with `lastSyncDate`. Movements already imported are never imported twice.
- On an account that is **not connected** it does not contact the bank: `status` is `ERROR` and `code` is `BANK_NOT_CONNECTED`, `BANK_CONNECTION_NOT_AVAILABLE_COUNTRY`, `BANK_DISCONNECTED_RECONNECTABLE` or `BANK_NOT_APPLICABLE_CASH`. `message` names the account and the menu option to use. Through the MCP the answer also carries a `guide` object `{state, windowUrl, docsTopic, agentCanConnect, nextStep}`: relay it as you would a `bankConnectionGuide` answer. `BANK_REAUTHORIZE_REQUIRED` and `BANK_CONNECTION_UNVERIFIED` do not block sync: it goes ahead. Call `bankConnectionGuide` to see them.
- `IN_PROGRESS` means another sync of the account is already running (UI, scheduled import or another agent). Nothing was started. Call `bankSyncStatus` every few seconds until `inProgress` is `false`; do not call `syncBank` again. Do the same if the call times out: the sync keeps running on the server.

Codes of a `syncBank` answer:

| `code` | `status` | Meaning | Resolution |
|--------|----------|---------|------------|
| `BANK_NOT_CONNECTED` | `ERROR` | The account (country Spain) was never connected | Relay the guide; the user connects it in Etendo |
| `BANK_CONNECTION_NOT_AVAILABLE_COUNTRY` | `ERROR` | Never connected, and the country is not Spain or is empty | Relay the guide; the user sets País = España if the account is in Spain, then connects it |
| `BANK_DISCONNECTED_RECONNECTABLE` | `ERROR` | The account is disconnected but reconnectable | Relay the guide; the user uses **Reconectar** |
| `BANK_NOT_APPLICABLE_CASH` | `ERROR` | Cash account | Do not retry; record movements with `createMovement` |
| `BANK_RECONNECT_REQUIRED` | `ERROR` | The bank refused the refresh: consent expired or revoked, invalid credentials or connection disabled | The user re-authorizes or reconnects in Etendo |
| `BANK_REFRESH_COOLDOWN` | `WARNING` | The bank allows a refresh only every so often | Wait `nextRefreshInMinutes` (when present) and retry |
| `BANK_REFRESH_IN_PROGRESS` | `WARNING` | The bank refresh did not finish in time | Poll `bankSyncStatus`; retry later |
| `BANK_REFRESH_FAILED` | `WARNING` | The refresh failed; the import still ran | Read `message`; retry later |
| `BANK_SYNC_NO_NEW_TRANSACTIONS` | `OK` or `WARNING` | The bank holds nothing new | Nothing to do |
| `BANK_SYNC_LOCK_UNAVAILABLE` | `ERROR` | Temporary: the per-account lock could not be taken | Retry in a few moments |
| `BANK_SYNC_DUPLICATE_CHECK_FAILED` | `ERROR` or `WARNING` | Some movements could not be checked against the imported ones and were skipped | Call `syncBank` again: it is safe and imports them |

### `disconnectBank` and `deleteBankConnection`

- `disconnectBank` stops the synchronization. The account keeps its bank link and history, so the user can reconnect later. Read the answer's `reconnectable`: when a bank connection is shared by several accounts, the account is unlinked instead (`permanent: true`, `reconnectable: false`). Repeating it on a still soft-disconnected account answers 200; once the account is unlinked a repeat answers 404.
- `deleteBankConnection` is **permanent**. The connection is deleted at the bank aggregator and the account is unlinked. Reconnecting starts from zero and may import again movements of periods already reconciled (duplicates). **Ask the user first and call it only after they confirm.** For a reversible stop use `disconnectBank`.

A connected account refuses manual bank statements (`409`, *synchronized with the bank*); `disconnectBank` lifts that refusal.

## Steps for the user

The agent relays these steps; the user performs them in Etendo, in **Tesorería > Cuentas** (use `windowUrl`). UI labels are quoted as the Spanish interface shows them.

### Connect an account from scratch (`BANK_NOT_CONNECTED`)

Applies to Bank and Card accounts shown as **Sin conexión** whose **País** is **España**. If the account's country is not Spain or is empty (`BANK_CONNECTION_NOT_AVAILABLE_COUNTRY`), **Conectar banco** is not offered: first open **Editar cuenta**, set **País** to **España** (only if the account really is in Spain) and save.

1. Click **Conectar banco** under the account name, or choose **Conectar banco** in the account's **⋮** menu. It is also in **Editar cuenta**, section **Conexión bancaria**.
2. Etendo shows **Conectando con tu banco…** and opens a separate window, **Conectar Cuenta**.
3. In **Elige tu banco**, search for the bank and select it.
4. Complete the authentication with the bank. The window closes by itself.

Optionally, set the import options in **Editar cuenta**, section **Conexión bancaria** (they may not be enabled for every account):

- **Importar desde**: movements are imported from this date.
- **Importar hasta**: leave it empty so every sync keeps bringing new movements.
- **Agrupación de extractos**: **Diaria**, **Semanal**, **Mensual** or **Por extracto**.

### Reconnect a disconnected account (`BANK_DISCONNECTED_RECONNECTABLE`)

1. In the account's **⋮** menu, choose **Reconectar**.
2. Complete the authentication with the bank.

**Reconectar** keeps the bank link and the history. **Conectar banco** (connect from scratch) is not offered on a reconnectable account.

### Re-authorize a stale connection (`BANK_REAUTHORIZE_REQUIRED`)

1. In the account's **⋮** menu, choose **Reconectar**.
2. Complete the authentication with the bank.

The **Re-autorizar** button in **Editar cuenta**, section **Conexión bancaria**, is a different case: it belongs to the notice that the bank authorization (consent) is about to expire. The agent does not report it as a state; an expired consent is reported as `BANK_DISCONNECTED_RECONNECTABLE`.

### Connection could not be checked (`BANK_CONNECTION_UNVERIFIED`)

Nothing is wrong that the agent can name. Tell the user to check the account in **Tesorería > Cuentas**, opening **Editar cuenta** > **Conexión bancaria**, and to contact support if the problem persists.

### Disconnect, or delete the connection

- **Desconectar banco** (account **⋮** menu, or **Editar cuenta**): stops the synchronization and keeps the link, so it can be reconnected later. Reversible.
- **Borrar conexión bancaria**: permanent. Reconnecting starts from zero and movements already imported may be imported again.

### Cash accounts (`BANK_NOT_APPLICABLE_CASH`)

A **Caja** account cannot be connected to a bank. Record its movements by hand (`createMovement`, see [Treasury](./treasury.md#account-movements)).

## Bank payments

A bank-initiated payment (PIS / PSD2) is **never** started by an agent: the person who owns the account authorizes it at the bank. The agent can still:

- Register a manual payment with `registerPayment` on the invoice ([Treasury](./treasury.md)).
- Call `bankConnectionGuide` on the account to tell the user what to do in Etendo.

| Call | Answer |
|------|--------|
| A PIS action on an invoice header (`pisSupplierAccounts`, `pisTemplates`, `pisPaymentStatus`, `cancelPisPayment`, `retryPisPayment`) or the `psd2GenerateBankPayment` button | `405 method_not_allowed`. The reason says bank transfers are authorized by a person in Etendo, and names `registerPayment` and `bankConnectionGuide` |
| `registerPayment` with the `pis` key | `422` |

## End-to-end usage example

The user asks: "Connect my Santander account."

1. Find the account:

   ```json
   { "tool": "etendo_list", "arguments": { "spec": "financial-account", "entity": "account", "filters": { "name": "Santander" }, "limit": 5 } }
   ```

2. Ask for the guide:

   ```json
   {
     "tool": "etendo_action",
     "arguments": {
       "spec": "financial-account", "entity": "account", "id": "<accountId>",
       "action": "bankConnectionGuide", "parameters": {}
     }
   }
   ```

3. Read the answer. The values below are illustrative; use the ones returned:

   ```json
   {
     "success": true,
     "response": {
       "data": {
       "state": "NOT_CONNECTED",
       "code": "BANK_NOT_CONNECTED",
       "accountName": "Santander",
       "message": "<text for the user, with the account name and the menu option>",
       "windowUrl": "<link to the Cuentas window>",
       "docsTopic": "bank connection",
       "agentCanConnect": false,
       "bankPaymentByAgent": false,
       "nextStep": "<first step for the user>"
       }
     }
   }
   ```

4. Reply to the user: connecting needs them to log in at their bank, which the agent cannot do. Give the `windowUrl` and the steps of [Connect an account from scratch](#connect-an-account-from-scratch-bank_not_connected). Once they confirm, call `syncBank` to import the movements.

## Error handling

| Status / code | Cause | Resolution |
|---------------|-------|------------|
| `success: true` with `response.data.status: "ERROR"` and a `BANK_*` code | A business refusal answered at transport level (see [Reading the answer](#configuration)) | Act on `response.data.code`, per the tables above |
| 403 *Access denied to spec for current role* | The role cannot use the bank connection | Use a role with access to the bank connection |
| 404 *Financial account not found* | Unknown id, or an account of another tenant | Take the id from `etendo_list` |
| 404 *No bank connection to disconnect for this account* | `disconnectBank` or `deleteBankConnection` on an account with no connection | Nothing to disconnect; call `bankConnectionGuide` |
| 405 `method_not_allowed` | A PIS action or a connect/reconnect button (`pSD2GetConsent`, `psd2ReconnectFa`, `psd2GetConnections`, `psd2RefreshConnections`) | Do not retry; follow the hint and call `bankConnectionGuide` |
| 409 *synchronized with the bank* | A manual bank statement on a connected account | `disconnectBank` first, if the user wants manual statements |
| 422 on `registerPayment` | The `pis` key was sent | Remove it; register a manual payment |
| 400 | The bank refused the disconnect | Read `detail`; ask the user to try in Etendo |
| 500 | A permanent disconnect left the account still linked, or an unexpected failure | Do not retry blindly; read `detail` and tell the user |

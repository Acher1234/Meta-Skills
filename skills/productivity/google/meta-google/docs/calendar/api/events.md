# `gws calendar events`

Google Calendar API `v3` — resource `events`. Back to [calendar](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema calendar.events.<method>`.

Split by method (one file each, too large for one file).

| Method | Write | Summary |
|---|---|---|
| [`delete`](events/delete.md) | ⚠️ | Deletes an event. |
| [`get`](events/get.md) |  | Returns an event based on its Google Calendar ID. |
| [`import`](events/import.md) | ⚠️ | Imports an event. This operation is used to add a private copy of an existing event to a calendar. |
| [`insert`](events/insert.md) | ⚠️ | Creates an event. |
| [`instances`](events/instances.md) |  | Returns instances of the specified recurring event. |
| [`list`](events/list.md) |  | Returns events on the specified calendar. |
| [`move`](events/move.md) | ⚠️ | Moves an event to another calendar, i.e. |
| [`patch`](events/patch.md) | ⚠️ | Updates an event. This method supports patch semantics. |
| [`quickAdd`](events/quickAdd.md) | ⚠️ | Creates an event based on a simple text string. |
| [`update`](events/update.md) | ⚠️ | Updates an event. |
| [`watch`](events/watch.md) | ⚠️ | Watch for changes to Events resources. |

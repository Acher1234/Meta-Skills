# `gws classroom registrations`

Google Classroom API `v1` — resource `registrations`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.registrations.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a `Registration`, causing Classroom to start sending notifications from the provided `feed` to the destination… |
| [`delete`](#delete) | ⚠️ | Deletes a `Registration`, causing Classroom to stop sending notifications for that `Registration`. |

### `create`  ⚠️ write

Creates a `Registration`, causing Classroom to start sending notifications from the provided `feed` to the destination provided in `cloudPubSubTopic`.

```bash
gws classroom registrations create --json '{…}'
```

- HTTP: `POST v1/registrations`
- Body `--json`: `Registration` — `expiryTime`, `feed`, `cloudPubsubTopic`, `registrationId`
- Returns: `Registration`
- Scopes: `classroom.push-notifications`

### `delete`  ⚠️ write

Deletes a `Registration`, causing Classroom to stop sending notifications for that `Registration`.

```bash
gws classroom registrations delete --params '{"registrationId": "REGISTRATION_ID"}'
```

- HTTP: `DELETE v1/registrations/{registrationId}`
- Returns: `Empty`
- Scopes: `classroom.push-notifications`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `registrationId` | path | string | ✓ | The `registration_id` of the `Registration` to be deleted. |

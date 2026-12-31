# `gws classroom registrations`

Google Classroom API `v1` — resource `registrations`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema classroom.registrations.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a `Registration`, causing Classroom to start sending notifications from the provided `feed` to the destination… |
| [`delete`](#delete) | ⚠️ | Deletes a `Registration`, causing Classroom to stop sending notifications for that `Registration`. |

### `create`  ⚠️ write

Creates a `Registration`, causing Classroom to start sending notifications from the provided `feed` to the destination provided in `cloudPubSubTopic`. Returns the created `Registration`. Currently, this will be the same as the argument, but with server-assigned fields such as `expiry_time` and `id` filled in. Note that any value specified for the `expiry_time` or `id` fields will be ignored.

```bash
gws classroom registrations create --json '{"expiryTime":"2026-01-01T09:00:00Z","cloudPubsubTopic":{"topicName":"…"},"feed":{"feedType":"DOMAIN_ROSTER_CHANGES"}}'
```

- Output: `{"expiryTime":"2026-01-01T09:00:00Z","cloudPubsubTopic":{"topicName":"…"},"registrationId":"…","feed":{"feedType":"DOMAIN_ROSTER_CHANGES"}}`

### `delete`  ⚠️ write

Deletes a `Registration`, causing Classroom to stop sending notifications for that `Registration`.

```bash
gws classroom registrations delete --params '{"registrationId": "REGISTRATION_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `registrationId` | string | ✓ | The `registration_id` of the `Registration` to be deleted. |

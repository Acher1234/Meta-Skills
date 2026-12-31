# `gws classroom userProfiles`

Google Classroom API `v1` — resource `userProfiles`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema classroom.userProfiles.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Returns a user profile. |

### `get`

Returns a user profile. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access this user profile, if no profile exists with the requested ID, or for access errors.

```bash
gws classroom userProfiles get --params '{"userId": "USER_ID"}'
```

- Output: `{"id":"…","name":{"fullName":"…","givenName":"…","familyName":"…"},"emailAddress":"…","verifiedTeacher":true,"photoUrl":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | Identifier of the profile to return. |

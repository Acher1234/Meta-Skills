# `gws meet spaces`

Google Meet API `v2` — resource `spaces`. Back to [meet](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema meet.spaces.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a space. For more information, see Manage meeting spaces. |
| [`endActiveConference`](#endactiveconference) | ⚠️ | Ends an active conference (if there's one). |
| [`get`](#get) |  | Gets details about a meeting space. |
| [`patch`](#patch) | ⚠️ | Updates details about a meeting space. |

### `create`  ⚠️ write

Creates a space. For more information, see Manage meeting spaces.

```bash
gws meet spaces create --json '{"name":"…","config":{"moderation":"OFF","attendanceReportGenerationType":"GENERATE_REPORT","entryPointAccess":"ALL"}}'
```

- Output: `{"name":"…","phoneAccess":[{"pin":"…","phoneNumber":"…","languageCode":"…"}],"config":{"moderation":"OFF","attendanceReportGenerationType":"GENERATE_REPORT","entryPointAccess":"ALL"},"meetingUri":"…","gatewaySipAccess":[{"sipAccessCode":"…","uri":"…"}]}`

### `endActiveConference`  ⚠️ write

Ends an active conference (if there's one). For more information, see Manage meeting spaces.

```bash
gws meet spaces endActiveConference --params '{"name": "spaces/SPACE_ID"}' --json '{}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the space. |

### `get`

Gets details about a meeting space. For more information, see Manage meeting spaces. For an example, see Get a meeting space.

```bash
gws meet spaces get --params '{"name": "spaces/SPACE_ID"}'
```

- Output: `{"name":"…","phoneAccess":[{"pin":"…","phoneNumber":"…","languageCode":"…"}],"config":{"moderation":"OFF","attendanceReportGenerationType":"GENERATE_REPORT","entryPointAccess":"ALL"},"meetingUri":"…","gatewaySipAccess":[{"sipAccessCode":"…","uri":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the space. |

### `patch`  ⚠️ write

Updates details about a meeting space. For more information, see Manage meeting spaces.

```bash
gws meet spaces patch --params '{"name": "spaces/SPACE_ID"}' --json '{"name":"…","config":{"moderation":"OFF","attendanceReportGenerationType":"GENERATE_REPORT","entryPointAccess":"ALL"}}'
```

- Output: `{"name":"…","phoneAccess":[{"pin":"…","phoneNumber":"…","languageCode":"…"}],"config":{"moderation":"OFF","attendanceReportGenerationType":"GENERATE_REPORT","entryPointAccess":"ALL"},"meetingUri":"…","gatewaySipAccess":[{"sipAccessCode":"…","uri":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Immutable. Resource name of the space. |
| `updateMask` | string |  | Optional. Field mask used to specify the fields to be updated in the space. |

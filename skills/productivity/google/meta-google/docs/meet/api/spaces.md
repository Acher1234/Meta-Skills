# `gws meet spaces`

Google Meet API `v2` — resource `spaces`. Back to [meet](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema meet.spaces.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a space. For more information, see Manage meeting spaces. |
| [`endActiveConference`](#endactiveconference) | ⚠️ | Ends an active conference (if there's one). |
| [`get`](#get) |  | Gets details about a meeting space. |
| [`patch`](#patch) | ⚠️ | Updates details about a meeting space. |

### `create`  ⚠️ write

Creates a space. For more information, see Manage meeting spaces.

```bash
gws meet spaces create --json '{…}'
```

- HTTP: `POST v2/spaces`
- Body `--json`: `Space` — `name`, `config`, `activeConference`, `meetingCode`, `meetingUri`, `gatewaySipAccess`, `phoneAccess`
- Returns: `Space`
- Scopes: `meetings.space.created`

### `endActiveConference`  ⚠️ write

Ends an active conference (if there's one).

```bash
gws meet spaces endActiveConference --params '{"name": "spaces/SPACE_ID"}' --json '{…}'
```

- HTTP: `POST v2/spaces/{spacesId}:endActiveConference`
- Body `--json`: `EndActiveConferenceRequest` — 
- Returns: `Empty`
- Scopes: `meetings.space.created`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the space. Format: `spaces/{space}`. `{space}` is the resource identifier for the space. It's a unique, server-generated ID and is case sensitive. For example, `jQCFfuBOdN5z`. For more informa… |

### `get`

Gets details about a meeting space.

```bash
gws meet spaces get --params '{"name": "spaces/SPACE_ID"}'
```

- HTTP: `GET v2/spaces/{spacesId}`
- Returns: `Space`
- Scopes: `meetings.space.created`, `meetings.space.readonly`, `meetings.space.settings`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the space. Format: `spaces/{space}` or `spaces/{meetingCode}`. `{space}` is the resource identifier for the space. It's a unique, server-generated ID and is case sensitive. For example, `jQCFf… |

### `patch`  ⚠️ write

Updates details about a meeting space.

```bash
gws meet spaces patch --params '{"name": "spaces/SPACE_ID"}' --json '{…}'
```

- HTTP: `PATCH v2/spaces/{spacesId}`
- Body `--json`: `Space` — `name`, `config`, `activeConference`, `meetingCode`, `meetingUri`, `gatewaySipAccess`, `phoneAccess`
- Returns: `Space`
- Scopes: `meetings.space.created`, `meetings.space.settings`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Immutable. Resource name of the space. Format: `spaces/{space}`. `{space}` is the resource identifier for the space. It's a unique, server-generated ID and is case sensitive. For example, `jQCFfuBOdN5z`. For more inform… |
| `updateMask` | query | string |  | Optional. Field mask used to specify the fields to be updated in the space. If update_mask isn't provided(not set, set with empty paths, or only has "" as paths), it defaults to update all fields provided with values in… |

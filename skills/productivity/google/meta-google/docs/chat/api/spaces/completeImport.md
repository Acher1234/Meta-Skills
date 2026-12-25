# `gws chat spaces completeImport`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `completeImport`  ⚠️ write

Completes the import process for the specified space and makes it visible to users. Requires user authentication and domain-wide delegation with the authorization scope: - `https://www.googleapis.com/auth/chat.import` For more information, see Authorize Google Chat apps to import data.

```bash
gws chat spaces completeImport --params '{"name": "spaces/SPACE_ID"}' --json '{}'
```

- Output: `{"space":{"name":"…","displayName":"…","type":"ROOM"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the import mode space. |

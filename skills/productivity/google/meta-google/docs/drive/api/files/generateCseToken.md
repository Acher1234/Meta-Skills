# `gws drive files generateCseToken`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `generateCseToken`

Generates a CSE token which can be used to create or update CSE files.

```bash
gws drive files generateCseToken
```

- HTTP: `GET files/generateCseToken`
- Returns: `GenerateCseTokenResponse`
- Scopes: `drive`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | query | string |  | The ID of the file for which the JWT should be generated. |
| `parent` | query | string |  | The ID of the expected parent of the file. |

# `gws drive files generateCseToken`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `generateCseToken`

Generates a CSE token which can be used to create or update CSE files.

```bash
gws drive files generateCseToken
```

- Output: `{"jwt":"…","currentKaclsId":"1","currentKaclsName":"…","fileId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string |  | The ID of the file for which the JWT should be generated. |
| `parent` | string |  | The ID of the expected parent of the file. |

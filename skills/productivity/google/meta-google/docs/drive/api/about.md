# `gws drive about`

Google Drive API `v3` — resource `about`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema drive.about.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets information about the user, the user's Drive, and system capabilities. |

### `get`

Gets information about the user, the user's Drive, and system capabilities. For more information, see Return user info. Required: The `fields` parameter must be set. To return the exact fields you need, see Return specific fields.

```bash
gws drive about get
```

- Output: `{"appInstalled":true,"user":{"displayName":"…","emailAddress":"…","photoLink":"…"},"maxUploadSize":"1","canCreateDrives":true,"folderColorPalette":["…"]}`

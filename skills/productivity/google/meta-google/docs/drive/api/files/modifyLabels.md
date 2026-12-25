# `gws drive files modifyLabels`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `modifyLabels`  ⚠️ write

Modifies the set of labels applied to a file. For more information, see Set a label field on a file. Returns a list of the labels that were added or modified.

```bash
gws drive files modifyLabels --params '{"fileId": "FILE_ID"}' --json '{"labelModifications":[{"removeLabel":true}]}'
```

- Output: `{"modifiedLabels":[{"id":"…","revisionId":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file to which the labels belong. |

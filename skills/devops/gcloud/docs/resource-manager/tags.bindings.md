# `gcloud resource-manager tags bindings`

Create and manipulate TagBindings. Back to [index](index.md).

### `create`  ⚠️ write

Creates a TagBinding resource.

```bash
gcloud resource-manager tags bindings create --parent --tag-value
gcloud resource-manager tags bindings create --tag-value=tagValues/123 --parent=//cloudresourcemanager.googleapis.com/projects/1234
gcloud resource-manager tags bindings create --tag-value=789/env/test --parent=//cloudresourcemanager.googleapis.com/projects/1234
```

- `--tag-value`: Tag value name or namespaced name. The name should be in the form…
- `--parent`: Full resource name of the resource to attach to the tagValue.
- `--location`: Region or zone of the resource to bind to the TagValue. This field is not…

Flags: `--async`

### `delete`  ⚠️ write

Deletes a TagBinding.

```bash
gcloud resource-manager tags bindings delete --parent --tag-value
gcloud resource-manager tags bindings delete --tag-value=tagValue/123 --parent=//cloudresourcemanager.googleapis.com/projects/1234
gcloud resource-manager tags bindings delete --tag-value=789/env/test --parent=//cloudresourcemanager.googleapis.com/projects/1234
```

- `--tag-value`: Tag value name or namespaced name. The name should be in the form…
- `--parent`: Full resource name of the resource attached to the tagValue.
- `--location`: Region or zone of the resource to unbind from the TagValue. This field is not…

Flags: `--async`

### `list`

Lists TagBindings bound to the specified resource.

```bash
gcloud resource-manager tags bindings list --parent
gcloud resource-manager tags bindings list --parent=//cloudresourcemanager.googleapis.com/projects/123
```

- `--parent`: Full resource name attached to the binding
- `--location`: Region or zone of the resource for listing TagBindings. This field should not…

Flags: `--effective`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

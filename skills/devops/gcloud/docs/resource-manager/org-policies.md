# `gcloud resource-manager org-policies`

Manage Org Policies. Back to [index](index.md).

### `allow`  ⚠️ write

Add values to an Organization Policy allowed_values list policy.

```bash
gcloud resource-manager org-policies allow ORG_POLICY_ID ALLOWED_VALUE … (--folder \| --organization \| --project)
```

- `--folder`: Folder ID.
- `--organization`: Organization ID.
- `--project`: Project ID. Overrides the default *core/project* property value for this…

### `delete`  ⚠️ write

Delete an Organization Policy.

```bash
gcloud resource-manager org-policies delete ORG_POLICY_ID (--folder \| --organization \| --project)
```

- `--folder`: Folder ID.
- `--organization`: Organization ID.
- `--project`: Project ID. Overrides the default *core/project* property value for this…

### `deny`  ⚠️ write

Add values to an Organization Policy denied_values list policy.

```bash
gcloud resource-manager org-policies deny ORG_POLICY_ID DENIED_VALUE … (--folder \| --organization \| --project)
```

- `--folder`: Folder ID.
- `--organization`: Organization ID.
- `--project`: Project ID. Overrides the default *core/project* property value for this…

### `describe`

Describe an Organization Policy.

```bash
gcloud resource-manager org-policies describe ORG_POLICY_ID (--folder \| --organization \| --project)
```

- `--folder`: Folder ID.
- `--organization`: Organization ID.
- `--project`: Project ID. Overrides the default *core/project* property value for this…

Flags: `--effective`

### `disable-enforce`  ⚠️ write

Turns off enforcement of boolean Organization Policy constraint.

```bash
gcloud resource-manager org-policies disable-enforce ORG_POLICY_ID (--folder \| --organization \| --project)
```

- `--folder`: Folder ID.
- `--organization`: Organization ID.
- `--project`: Project ID. Overrides the default *core/project* property value for this…

### `enable-enforce`  ⚠️ write

Turns on enforcement of boolean Organization Policy constraint.

```bash
gcloud resource-manager org-policies enable-enforce ORG_POLICY_ID (--folder \| --organization \| --project)
```

- `--folder`: Folder ID.
- `--organization`: Organization ID.
- `--project`: Project ID. Overrides the default *core/project* property value for this…

### `list`

List Organization Policies associated with the specified resource.

```bash
gcloud resource-manager org-policies list (--folder \| --organization \| --project)
```

- `--folder`: Folder ID.
- `--organization`: Organization ID.
- `--project`: Project ID. Overrides the default *core/project* property value for this…

Flags: `--filter`, `--limit`, `--page-size`, `--show-unset`, `--sort-by`, `--uri`

### `set-policy`

Set Organization Policy.

```bash
gcloud resource-manager org-policies set-policy POLICY_FILE (--folder \| --organization \| --project)
```

- `--folder`: Folder ID.
- `--organization`: Organization ID.
- `--project`: Project ID. Overrides the default *core/project* property value for this…

# `gcloud org-policies`

Create and manage Organization Policies. Back to [index](index.md).

### `delete`  ⚠️ write

Delete an organization policy.

```bash
gcloud org-policies delete CONSTRAINT (--folder \| --organization \| --project)
gcloud org-policies delete gcp.resourceLocations --project=foo-project
```

- `--folder`: Folder ID.
- `--organization`: Organization ID.
- `--project`: Project ID. Overrides the default *core/project* property value for this…

Flags: `--etag`

### `delete-custom-constraint`  ⚠️ write

Deletes a custom constraint.

```bash
gcloud org-policies delete-custom-constraint CUSTOM_CONSTRAINT --organization
gcloud org-policies delete-custom-constraint custom.myCustomConstraint --organization=1234
```

- `--organization`: Organization ID.

### `describe`

Describe an organization policy.

```bash
gcloud org-policies describe CONSTRAINT (--folder \| --organization \| --project)
gcloud org-policies describe gcp.resourceLocations --project=foo-project
```

- `--folder`: Folder ID.
- `--organization`: Organization ID.
- `--project`: Project ID. Overrides the default *core/project* property value for this…

Flags: `--effective`

### `describe-custom-constraint`

Describe a custom constraint.

```bash
gcloud org-policies describe-custom-constraint CUSTOM_CONSTRAINT --organization
gcloud org-policies describe-custom-constraint custom.myCustomConstraint --organization=1234
```

- `--organization`: Organization ID.

### `list`

List the policies set on a resource.

```bash
gcloud org-policies list (--folder \| --organization \| --project)
gcloud org-policies list --project=foo-project
```

- `--folder`: Folder ID.
- `--organization`: Organization ID.
- `--project`: Project ID. Overrides the default *core/project* property value for this…

Flags: `--filter`, `--limit`, `--page-size`, `--show-unset`, `--sort-by`, `--uri`

### `list-custom-constraints`

Lists the custom constraints set on an organization.

```bash
gcloud org-policies list-custom-constraints --organization
gcloud org-policies list-custom-constraints --organization=1234
```

- `--organization`: Organization ID.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `reset`  ⚠️ write

Reset the policy to the default for the constraint.

```bash
gcloud org-policies reset CONSTRAINT (--folder \| --organization \| --project)
gcloud org-policies reset gcp.resourceLocations --project=foo-project
```

- `--folder`: Folder ID.
- `--organization`: Organization ID.
- `--project`: Project ID. Overrides the default *core/project* property value for this…

Flags:  (+1 more: `--help`)

### `set-custom-constraint`  ⚠️ write

Set a custom constraint from a JSON or YAML file.

```bash
gcloud org-policies set-custom-constraint CUSTOM_CONSTRAINT_FILE
gcloud org-policies set-custom-constraint ./sample_path
```

### `set-policy`  ⚠️ write

Set an organization policy from a JSON or YAML file.

```bash
gcloud org-policies set-policy POLICY_FILE
gcloud org-policies set-policy ./sample_path
```

Flags:  (+1 more: `--help`)

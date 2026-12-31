# `gcloud lustre instances directory-policies`

Manage Directory Policy resources. Back to [index](index.md).

### `create`  ⚠️ write

Create directoryPolicies.

```bash
gcloud lustre instances directory-policies create DIRECTORY_POLICY --directory-path
gcloud lustre instances directory-policies create
```

- `--directory-path`: The lustre instance filesystem full path of the directory. It must start with…
- `--location`: The location id of the directoryPolicy resource. To set the `location`…

Flags: `--async`, `--instance`

### `delete`  ⚠️ write

Delete directoryPolicies.

```bash
gcloud lustre instances directory-policies delete DIRECTORY_POLICY
gcloud lustre instances directory-policies delete
```

- `--location`: The location id of the directoryPolicy resource. To set the `location`…

Flags: `--async`, `--instance`

### `describe`

Describe directoryPolicies.

```bash
gcloud lustre instances directory-policies describe DIRECTORY_POLICY
gcloud lustre instances directory-policies describe
```

- `--location`: The location id of the directoryPolicy resource. To set the `location`…

Flags: `--instance`

### `list`

List directoryPolicies.

```bash
gcloud lustre instances directory-policies list --instance
gcloud lustre instances directory-policies list
```

- `--instance`: ID of the instance or fully qualified identifier for the instance. To set the…
- `--location`: The location id of the instance resource. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

# `gcloud artifacts packages`

Manage Artifact Registry packages. Back to [index](index.md).

### `delete`  ⚠️ write

Delete an Artifact Registry package.

```bash
gcloud artifacts packages delete PACKAGE
gcloud artifacts packages delete my-pkg
```

- `--location`: Location of the package. Overrides the default artifacts/location property…

Flags: `--async`, `--repository`

### `describe`

Describe an Artifact Registry package.

```bash
gcloud artifacts packages describe PACKAGE
gcloud artifacts packages describe my-pkg
```

- `--location`: Location of the package. Overrides the default artifacts/location property…

Flags: `--repository`

### `list`

List Artifact Registry packages.

```bash
gcloud artifacts packages list
gcloud artifacts packages list --limit=5
gcloud artifacts packages list --filter='name="projects/my-project/locations/us/repositories/my-repo/packages/my-pkg"
```

- `--location`: Location of the repository. To set the `location` attribute: * provide the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--page-size`, `--repository`, `--sort-by`

### `update`  ⚠️ write

Update annotations on an Artifact Registry package.

```bash
gcloud artifacts packages update PACKAGE
gcloud artifacts packages update my-pkg --annotations=key1=value1,key2=value2
gcloud artifacts packages update my-pkg --annotations={}
```

- `--location`: Location of the package. Overrides the default artifacts/location property…
- `--annotations`: List of annotations in the format of KEY=VALUE pairs to add, update, or…

Flags: `--repository`

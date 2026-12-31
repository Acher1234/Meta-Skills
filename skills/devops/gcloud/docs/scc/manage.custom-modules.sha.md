# `gcloud scc manage custom-modules sha`

Manage Security Health Analytics custom modules. Back to [index](index.md).

### `create`  ⚠️ write

Create an Security Health Analytics custom module.

```bash
gcloud scc manage custom-modules sha create --custom-config-from-file --display-name --enablement-state (--folder \| --organization \| --parent \| --project)
```

- `--custom-config-from-file`: Path to a YAML custom configuration file. Use a full or relative path to a…
- `--display-name`: The display name of the custom module.
- `--enablement-state`: Sets the enablement state of the Security Health Analytics custom module.…
- `--folder`: Folder associated with the custom module.
- `--organization`: Organization associated with the custom module.

Flags: `--parent`, `--project`, `--validate-only`

### `delete`  ⚠️ write

Delete a Security Health Analytics custom module.

```bash
gcloud scc manage custom-modules sha delete MODULE_ID_OR_NAME
```

Flags: `--folder`, `--organization`, `--parent`, `--project`, `--validate-only`

### `describe`

Get the details of a Security Health Analytics custom module.

```bash
gcloud scc manage custom-modules sha describe MODULE_ID_OR_NAME
```

Flags: `--folder`, `--organization`, `--parent`, `--project`

### `describe-effective`

Get effective the details of a Security Health Analytics effective custom module.

```bash
gcloud scc manage custom-modules sha describe-effective MODULE_ID_OR_NAME
```

Flags: `--folder`, `--organization`, `--parent`, `--project`

### `list`

List the details of Security Health Analyics custom modules.

```bash
gcloud scc manage custom-modules sha list (--folder \| --organization \| --parent \| --project)
```

- `--folder`: Folder associated with the custom module.
- `--organization`: Organization associated with the custom module.
- `--parent`: Parent associated with the custom module. Can be one of organizations/<id>,…
- `--project`: Project associated with the custom module.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list-descendant`

List the details of the resident and descendant Security Health Analytics custom modules.

```bash
gcloud scc manage custom-modules sha list-descendant (--folder \| --organization \| --parent \| --project)
```

- `--folder`: Folder associated with the custom module.
- `--organization`: Organization associated with the custom module.
- `--parent`: Parent associated with the custom module. Can be one of organizations/<id>,…
- `--project`: Project associated with the custom module.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list-effective`

List the details of an Security Health Analytics effective custom module.

```bash
gcloud scc manage custom-modules sha list-effective (--folder \| --organization \| --parent \| --project)
```

- `--folder`: Folder associated with the custom module.
- `--organization`: Organization associated with the custom module.
- `--parent`: Parent associated with the custom module. Can be one of organizations/<id>,…
- `--project`: Project associated with the custom module.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `simulate`

Command to simulate a SHA custom module.

```bash
gcloud scc manage custom-modules sha simulate --custom-config-from-file (--folder \| --organization \| --parent \| --project) --resource-from-file
```

- `--custom-config-from-file`: Path to a YAML custom configuration file. Use a full or relative path to a…
- `--folder`: Folder associated with the custom module.
- `--organization`: Organization associated with the custom module.
- `--parent`: Parent associated with the custom module. Can be one of organizations/<id>,…
- `--project`: Project associated with the custom module.

Flags: `--resource-from-file`

### `update`  ⚠️ write

Update a Security Health Analytics custom module.

```bash
gcloud scc manage custom-modules sha update MODULE_ID_OR_NAME
```

Flags: `--custom-config-file`, `--enablement-state`, `--folder`, `--organization`, `--parent`, `--project`, `--validate-only`

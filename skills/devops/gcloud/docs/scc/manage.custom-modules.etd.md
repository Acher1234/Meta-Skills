# `gcloud scc manage custom-modules etd`

Manage custom modules. Back to [index](index.md).

### `create`  ⚠️ write

Create an Event Threat Detection custom module.

```bash
gcloud scc manage custom-modules etd create --custom-config-file --display-name --enablement-state (--folder \| --organization \| --parent \| --project) --module-type
```

- `--custom-config-file`: Path to a JSON custom configuration file of the ETD custom module. Use a full…
- `--display-name`: The display name of the custom module.
- `--enablement-state`: Sets the enablement state of the Event Threat Detection custom module. Valid…
- `--folder`: Folder associated with the custom module.
- `--module-type`: Type of the custom module. For a list of valid module types please visit…

Flags: `--organization`, `--parent`, `--project`, `--validate-only`

### `delete`  ⚠️ write

Delete an Event Threat Detection custom module.

```bash
gcloud scc manage custom-modules etd delete MODULE_ID_OR_NAME
```

Flags: `--folder`, `--organization`, `--parent`, `--project`, `--validate-only`

### `describe`

Get the details of a Event Threat Detection custom module.

```bash
gcloud scc manage custom-modules etd describe MODULE_ID_OR_NAME
```

Flags: `--folder`, `--organization`, `--parent`, `--project`

### `describe-effective`

Get the effective details of a Event Threat Detection effective custom module.

```bash
gcloud scc manage custom-modules etd describe-effective MODULE_ID_OR_NAME
```

Flags: `--folder`, `--organization`, `--parent`, `--project`

### `list`

List details of resident and inherited Event Threat Detection Custom Modules.

```bash
gcloud scc manage custom-modules etd list (--folder \| --organization \| --parent \| --project)
```

- `--folder`: Folder associated with the custom module.
- `--organization`: Organization associated with the custom module.
- `--parent`: Parent associated with the custom module. Can be one of organizations/<id>,…
- `--project`: Project associated with the custom module.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list-descendant`

List the details of the resident and descendant Event Threat Detection custom modules.

```bash
gcloud scc manage custom-modules etd list-descendant (--folder \| --organization \| --parent \| --project)
```

- `--folder`: Folder associated with the custom module.
- `--organization`: Organization associated with the custom module.
- `--parent`: Parent associated with the custom module. Can be one of organizations/<id>,…
- `--project`: Project associated with the custom module.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list-effective`

List the details of an Event Threat Detection effective custom module.

```bash
gcloud scc manage custom-modules etd list-effective (--folder \| --organization \| --parent \| --project)
```

- `--folder`: Folder associated with the custom module.
- `--organization`: Organization associated with the custom module.
- `--parent`: Parent associated with the custom module. Can be one of organizations/<id>,…
- `--project`: Project associated with the custom module.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update an Event Threat Detection custom module.

```bash
gcloud scc manage custom-modules etd update MODULE_ID_OR_NAME
```

Flags: `--custom-config-file`, `--enablement-state`, `--folder`, `--organization`, `--parent`, `--project`, `--validate-only`

### `validate`

Command to validate an ETD custom module.

```bash
gcloud scc manage custom-modules etd validate --custom-config-file (--folder \| --organization \| --parent \| --project) --module-type
```

- `--custom-config-file`: Path to a JSON custom configuration file of the ETD custom module. Use a full…
- `--folder`: Folder associated with the custom module.
- `--module-type`: Type of the custom module. For a list of valid module types please visit…
- `--organization`: Organization associated with the custom module.
- `--parent`: Parent associated with the custom module. Can be one of organizations/<id>,…

Flags: `--project`

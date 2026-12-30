# `gcloud scc custom-modules sha`

Manage Security Health Analytics custom modules. Back to [index](index.md).

### `create`  ⚠️ write

Create a Security Health Analytics custom module.

```bash
gcloud scc custom-modules sha create --custom-config-from-file --display-name --enablement-state
gcloud scc custom-modules sha create --organization=organizations/ORGANIZATION_ID --display-name="test_display_name" --enablement-state="ENABLED" --custom-config-from-file=custom_config.yaml
gcloud scc custom-modules sha create --folder=folders/FOLDER_ID --display-name="test_display_name" --enablement-state="ENABLED" --custom-config-from-file=custom_config.yaml
```

- `--display-name`: Sets the display name of the Security Health Analytics custom module. This…
- `--enablement-state`: Sets the enablement state of the Security Health Analytics custom module. From…
- `--custom-config-from-file`: Path to a YAML file that contains the configuration for the Security Health…
- `--organization`: Organization where the Security Health Analytics custom module resides.…
- `--folder`: Folder where the Security Health Analytics custom module resides. Formatted as…

Flags: `--project`

### `delete`  ⚠️ write

Delete a Security Health Analytics custom module.

```bash
gcloud scc custom-modules sha delete CUSTOM_MODULE
gcloud scc custom-modules sha delete 123456 --organization=organizations/ORGANIZATION_ID
gcloud scc custom-modules sha delete 123456 --folder=folders/FOLDER_ID
```

- `--organization`: Organization where the Security Health Analytics custom module resides.…
- `--folder`: Folder where the Security Health Analytics custom module resides. Formatted as…

Flags: `--project`

### `get`

Get the details of a Security Health Analytics custom module.

```bash
gcloud scc custom-modules sha get CUSTOM_MODULE
gcloud scc custom-modules sha get 123456 --organization=organizations/ORGANIZATION_ID
gcloud scc custom-modules sha get 123456 --folder=folders/FOLDER_ID
```

- `--organization`: Organization from which to get the custom module details. Formatted as…
- `--folder`: Folder from which to get the custom module details. Formatted as `folders/456`…

Flags: `--project`

### `get-effective`

Get the details of a Security Health Analytics custom module with effective enablement state.

```bash
gcloud scc custom-modules sha get-effective CUSTOM_MODULE
gcloud scc custom-modules sha get-effective 123456 --organization=organizations/ORGANIZATION_ID
gcloud scc custom-modules sha get-effective 123456 --folder=folders/FOLDER_ID
```

- `--organization`: Organization from which to get the custom module details. Formatted as…
- `--folder`: Folder from which to get the custom module details. Formatted as `folders/456`…

Flags: `--project`

### `list`

List the details of Security Health Analytics custom modules.

```bash
gcloud scc custom-modules sha list (--folder \| --organization \| --project)
gcloud scc custom-modules sha list --organization=organizations/ORGANIZATION_ID
gcloud scc custom-modules sha list --folder=folders/FOLDER_ID
```

- `--project`: ID or number of the project for listing the Security Health Analytics custom…
- `--organization`: Organization for listing the Security Health Analytics custom modules created…
- `--folder`: Folder for listing the Security Health Analytics custom modules created at the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list-descendant`

List the details of the resident and descendant Security Health Analytics custom modules.

```bash
gcloud scc custom-modules sha list-descendant (--folder \| --organization \| --project)
gcloud scc custom-modules sha list-descendant --organization=organizations/ORGANIZATION_ID
gcloud scc custom-modules sha list-descendant --folder=folders/FOLDER_ID
```

- `--project`: ID or number of the project for listing the Security Health Analytics custom…
- `--organization`: Organization for listing the Security Health Analytics custom modules created…
- `--folder`: Folder for listing the Security Health Analytics custom modules created at the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list-effective`

List the details of Security Health Analytics custom modules with effective enablement states.

```bash
gcloud scc custom-modules sha list-effective (--folder \| --organization \| --project)
gcloud scc custom-modules sha list-effective --organization=organizations/ORGANIZATION_ID
gcloud scc custom-modules sha list-effective --folder=folders/FOLDER_ID
```

- `--project`: ID or number of the project for listing the effective Security Health…
- `--organization`: Organization for listing the effective Security Health Analytics custom…
- `--folder`: Folder for listing the effective Security Health Analytics custom modules…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `simulate`

Validates a Security Health Analytics custom module.

```bash
gcloud scc custom-modules sha simulate --custom-config-from-file (--folder \| --organization \| --project) --resource-from-file
gcloud scc custom-modules sha simulate --organization=organizations/ORGANIZATION_ID --custom-config-from-file=/tmp/custom_config.yaml --resource-from-file=/tmp/resource.yaml
gcloud scc custom-modules sha simulate --folder=folders/FOLDER_ID --custom-config-from-file=/tmp/custom_config.yaml --resource-from-file=/tmp/resource.yaml
```

- `--project`: ID or number of the project that will own the Security Health Analytics custom…
- `--organization`: Organization that will own the Security Health Analytics custom module.…
- `--custom-config-from-file`: Path to a YAML file that contains the configuration for the Security Health…
- `--resource-from-file`: Path to a YAML file that contains the resource data to validate the Security…
- `--folder`: Folder that will own the Security Health Analytics custom module. Formatted as…

### `update`  ⚠️ write

Update a Security Health Analytics custom module.

```bash
gcloud scc custom-modules sha update CUSTOM_MODULE
gcloud scc custom-modules sha update 123456 --organization=organizations/ORGANIZATION_ID --enablement-state="ENABLED" --custom-config-from-file=custom_config.yaml
gcloud scc custom-modules sha update 123456 --folder=folders/FOLDER_ID --enablement-state="ENABLED" --custom-config-from-file=custom_config.yaml
```

- `--organization`: Organization where the Security Health Analytics custom module resides.…
- `--enablement-state`: Sets the enablement state of the Security Health Analytics custom module. From…
- `--custom-config-from-file`: Path to a YAML file that contains the configuration for the Security Health…
- `--folder`: Folder where the Security Health Analytics custom module resides. Formatted as…

Flags: `--project` (+1 more: `--help`)

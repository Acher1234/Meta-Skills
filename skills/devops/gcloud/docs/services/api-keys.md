# `gcloud services api-keys`

Manage API keys. Back to [index](index.md).

### `create`  ⚠️ write

Create an API key.

```bash
gcloud services api-keys create
gcloud services api-keys create --display-name="test name" --allowed-ips=2620:15c:2c4:203:2776:1f90:6b3b:217,104.133.8.78 --api-target=service=bar.googleapis.com
gcloud services api-keys create --annotations=foo=bar,abc=def --api-target=service=bar.googleapis.com
```

- `--display-name`: Display name of the key to create.
- `--allowed-ips`: A list of the caller IP addresses that are allowed to make API calls with this…
- `--api-target`: Repeatable. Specify service and optionally one or multiple specific methods.…
- `--annotations`: Annotations are key resource. Specify annotations as a key-value dictionary…

Flags: `--allowed-application`, `--allowed-bundle-ids`, `--allowed-referrers`, `--async`, `--key-id`, `--service-account`

### `delete`  ⚠️ write

Delete an API key.

```bash
gcloud services api-keys delete KEY
```

- `--location`: Location of the key. To set the `location` attribute: * provide the argument…

Flags: `--async`, `--check-existing-usage`

### `describe`

Describe an API key's metadata.

```bash
gcloud services api-keys describe KEY
gcloud services api-keys describe 1234 OR
gcloud services api-keys describe projects/myproject/locations/global/keys/1234
```

- `--location`: Location of the key. To set the `location` attribute: * provide the argument…

### `get-key-string`

Get the key string of an API key.

```bash
gcloud services api-keys get-key-string KEY
```

- `--location`: Location of the key. To set the `location` attribute: * provide the argument…

### `list`

Lists API keys.

```bash
gcloud services api-keys list
```

Flags: `--filter`, `--limit`, `--page-size`, `--show-deleted`, `--sort-by`, `--uri`

### `lookup`

Look up resource name of a key string.

```bash
gcloud services api-keys lookup KEY_STRING
```

### `undelete`  ⚠️ write

Undelete an API key.

```bash
gcloud services api-keys undelete KEY (--key-string)
```

- `--key-string`: Key String of the key.
- `--location`: Location of the key. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `update`  ⚠️ write

Update an API key's metadata.

```bash
gcloud services api-keys update KEY
gcloud services api-keys update projects/myproject/locations/global/keys/my-key-id --display-name="test name" --allowed-ips=2620:15c:2c4:203:2776:1f90:6b3b:217,104.133.8.78
gcloud services api-keys update projects/myproject/locations/global/keys/my-key-id --annotations=foo=bar,abc=def
```

- `--location`: Location of the key. To set the `location` attribute: * provide the argument…
- `--display-name`: Display name of the key to update.
- `--allowed-ips`: A list of the caller IP addresses that are allowed to make API calls with this…
- `--annotations`: Annotations are key resource. Specify annotations as a key-value dictionary…

Flags: `--allowed-application`, `--allowed-bundle-ids`, `--allowed-referrers`, `--api-target`, `--append`, `--async`, `--check-existing-usage` (+1 more: `--help`)

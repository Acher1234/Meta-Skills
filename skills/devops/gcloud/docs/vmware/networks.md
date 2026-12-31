# `gcloud vmware networks`

Manage VMware Engine networks in Google Cloud VMware Engine. Back to [index](index.md).

### `create`  ⚠️ write

Create a Google Cloud VMware Engine network.

```bash
gcloud vmware networks create VMWARE_ENGINE_NETWORK --type
gcloud vmware networks create my-network --type=STANDARD --location=global --project=my-project
gcloud vmware networks create my-network --type=STANDARD
```

- `--type`: Type of the VMware Engine network. _TYPE_ must be one of: *LEGACY*::: Network…
- `--location`: The resource name of the location. To set the `location` attribute: * provide…

Flags: `--async`, `--description`

### `delete`  ⚠️ write

Delete a Google Cloud VMware Engine network.

```bash
gcloud vmware networks delete VMWARE_ENGINE_NETWORK
gcloud vmware networks delete my-network --location=global --project=my-project
gcloud vmware networks delete my-network
```

- `--location`: The resource name of the location. To set the `location` attribute: * provide…

Flags: `--async`

### `describe`

Describe a Google Cloud VMware Engine network.

```bash
gcloud vmware networks describe VMWARE_ENGINE_NETWORK
gcloud vmware networks describe my-network --location=global --project=my-project
gcloud vmware networks describe my-network
```

- `--location`: The resource name of the location. To set the `location` attribute: * provide…

### `list`

List Google Cloud VMware Engine networks.

```bash
gcloud vmware networks list
gcloud vmware networks list --location=global --project=my-project
gcloud vmware networks list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Google Cloud VMware Engine network.

```bash
gcloud vmware networks update VMWARE_ENGINE_NETWORK
gcloud vmware networks update my-network --location=global --project=my-project --description='Example description'
gcloud vmware networks update my-network --description='Example description'
```

- `--location`: The resource name of the location. To set the `location` attribute: * provide…
- `--description`: Text describing the VMware Engine network

Flags: `--async`

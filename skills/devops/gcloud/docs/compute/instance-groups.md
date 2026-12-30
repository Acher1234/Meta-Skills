# `gcloud compute instance-groups`

Read and manipulate Compute Engine instance groups. Back to [index](index.md).

### `describe`

Display detailed information about an instance group.

```bash
gcloud compute instance-groups describe NAME
gcloud compute instance-groups describe --region=us-central1
gcloud compute instance-groups describe --zone=us-central1-b
```

- `--region`: Region of the instance group to describe. If not specified, you might be…
- `--zone`: Zone of the instance group to describe. If not specified, you might be…

### `get-named-ports`

Lists the named ports for an instance group resource.

```bash
gcloud compute instance-groups get-named-ports NAME
gcloud compute instance-groups get-named-ports example-instance-group --zone=us-central1-a
```

- `--region`: Region of the instance group to operate on. If not specified, you might be…
- `--zone`: Zone of the instance group to operate on. If not specified, you might be…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list`

List Google Compute Engine instance groups.

```bash
gcloud compute instance-groups list [NAME …]
gcloud compute instance-groups list
gcloud compute instance-groups list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--only-managed`, `--only-unmanaged`, `--page-size`, `--regexp`, `--regions`, `--sort-by`, `--zones`

### `list-instances`

List instances present in the instance group.

```bash
gcloud compute instance-groups list-instances NAME
```

- `--region`: Region of the instance group to operate on. If not specified, you might be…
- `--zone`: Zone of the instance group to operate on. If not specified, you might be…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--sort-by`, `--uri`

### `set-named-ports`  ⚠️ write

Sets the list of named ports for an instance group.

```bash
gcloud compute instance-groups set-named-ports NAME --named-ports
gcloud compute instance-groups set-named-ports example-instance-group --named-ports=example-service:1111 --zone=us-central1-a
gcloud compute instance-groups set-named-ports example-instance-group --named-ports="" --zone=us-central1-a
```

- `--named-ports`: The comma-separated list of key:value pairs representing the service name and…
- `--region`: Region of the instance group to operate on. If not specified, you might be…
- `--zone`: Zone of the instance group to operate on. If not specified, you might be…

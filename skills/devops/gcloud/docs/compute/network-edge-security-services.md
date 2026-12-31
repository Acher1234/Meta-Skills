# `gcloud compute network-edge-security-services`

Read and manipulate network edge security services. Back to [index](index.md).

### `create`  ⚠️ write

Create a Compute Engine network edge security service.

```bash
gcloud compute network-edge-security-services create NAME
```

- `--region`: Region of the network edge security service to create. Overrides the default…

Flags: `--description`, `--security-policy`, `--security-policy-region`

### `delete`  ⚠️ write

Delete network edge security services.

```bash
gcloud compute network-edge-security-services delete NAME
```

- `--region`: Region of the network edge security service to delete. Overrides the default…

### `describe`

Describe a Compute Engine network edge security service.

```bash
gcloud compute network-edge-security-services describe NAME
```

- `--region`: Region of the network edge security service to describe. Overrides the default…

### `list`

List Google Compute Engine network edge security services.

```bash
gcloud compute network-edge-security-services list
gcloud compute network-edge-security-services list
gcloud compute network-edge-security-services list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update a network edge security service.

```bash
gcloud compute network-edge-security-services update NAME
```

- `--region`: Region of the network edge security service to update. Overrides the default…

Flags: `--description`, `--security-policy`, `--security-policy-region`

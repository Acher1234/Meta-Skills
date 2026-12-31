# `gcloud compute target-instances`

Read and manipulate Compute Engine virtual target instances. Back to [index](index.md).

### `create`  ⚠️ write

Create a target instance for handling traffic from a forwarding rule.

```bash
gcloud compute target-instances create NAME --instance
```

- `--instance`: The name of the virtual machine instance that will handle the traffic.
- `--zone`: Zone of the target instance to operate on. If not specified and the…

Flags: `--description`, `--instance-zone`, `--network`

### `delete`  ⚠️ write

Delete target instances.

```bash
gcloud compute target-instances delete NAME …
```

- `--zone`: Zone of the target instances to delete. If not specified and the…

### `describe`

Describe a target instance.

```bash
gcloud compute target-instances describe NAME
```

- `--zone`: Zone of the target instance to describe. If not specified and the…

### `list`

List Google Compute Engine target instances.

```bash
gcloud compute target-instances list [NAME …]
gcloud compute target-instances list
gcloud compute target-instances list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--sort-by`, `--zones`

### `update`  ⚠️ write

Update a Compute Engine target instance.

```bash
gcloud compute target-instances update NAME
```

- `--zone`: Zone of the target instance to update. If not specified and the `compute/zone`…

Flags: `--security-policy`, `--security-policy-region`

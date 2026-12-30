# `gcloud compute interconnects cross-site-networks`

Create or manipulate cross site networks. Back to [index](index.md).

### `create`  ⚠️ write

Create a Compute Engine cross site network.

```bash
gcloud compute interconnects cross-site-networks create NAME
gcloud compute interconnects cross-site-networks create example-csn --description="Example cross site network"
```

- `--description`: An optional, textual description for the cross site network.

### `delete`  ⚠️ write

Delete Compute Engine cross site networks.

```bash
gcloud compute interconnects cross-site-networks delete NAME …
gcloud compute interconnects cross-site-networks delete example-csn
```

### `describe`

Describe a Compute Engine cross site network.

```bash
gcloud compute interconnects cross-site-networks describe NAME
gcloud compute interconnects cross-site-networks describe example-csn
```

### `list`

List Google Compute Engine cross site networks.

```bash
gcloud compute interconnects cross-site-networks list
gcloud compute interconnects cross-site-networks list
gcloud compute interconnects cross-site-networks list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update a Compute Engine cross site network.

```bash
gcloud compute interconnects cross-site-networks update NAME
gcloud compute interconnects cross-site-networks update example-csn --description="New description"
```

- `--description`: An optional, textual description for the cross site network.

# `gcloud compute addresses`

Read and manipulate Compute Engine addresses. Back to [index](index.md).

### `create`  ⚠️ write

Reserve IP addresses.

```bash
gcloud compute addresses create [NAME …]
```

- `--region`: Region of the addresses to create. Overrides the default *compute/region*…

Flags: `--addresses`, `--description`, `--endpoint-type`, `--global`, `--internal-range`, `--ip-collection`, `--ip-version`, `--network`, `--network-attachment`, `--network-tier`, `--prefix-length`, `--purpose`, `--service-class-id`, `--subnet`

### `delete`  ⚠️ write

Release reserved IP addresses.

```bash
gcloud compute addresses delete NAME …
```

- `--region`: Region of the addresses to delete. Overrides the default *compute/region*…

Flags: `--global`

### `describe`

Display detailed information about a reserved static address.

```bash
gcloud compute addresses describe NAME
```

- `--region`: Region of the address to describe. Overrides the default *compute/region*…

Flags: `--global`

### `list`

List addresses.

```bash
gcloud compute addresses list [NAME …]
gcloud compute addresses list
gcloud compute addresses list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--global`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`

### `move`  ⚠️ write

Move an address to another project.

```bash
gcloud compute addresses move NAME --target-project
```

- `--target-project`: The target project to move address to. It can be either a project name or a…
- `--region`: Region of the address to operate on. Overrides the default *compute/region*…

Flags: `--description`, `--global`, `--new-name`

### `update`  ⚠️ write

Update an address's labels.

```bash
gcloud compute addresses update NAME
```

- `--region`: Region of the address to operate on. Overrides the default *compute/region*…

Flags: `--global` (+3 more: `--help`)

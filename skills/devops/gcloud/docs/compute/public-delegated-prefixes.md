# `gcloud compute public-delegated-prefixes`

Manage public delegated prefix resources. Back to [index](index.md).

### `create`  ⚠️ write

Creates a Compute Engine public delegated prefix.

```bash
gcloud compute public-delegated-prefixes create NAME (--public-advertised-prefix \| --public-delegated-prefix) --range
```

- `--public-advertised-prefix`: Public advertised prefix that this delegated prefix is created from.
- `--public-delegated-prefix`: Regional Public delegated prefix that this delegated prefix is created from.
- `--range`: IP range from this public delegated prefix that should be delegated, in CIDR…
- `--region`: Region of the public delegated prefix to operate on. Overrides the default…

Flags: `--allocatable-prefix-length`, `--description`, `--enable-live-migration`, `--global`, `--mode`, `--purpose`

### `delete`  ⚠️ write

Deletes a Compute Engine public delegated prefix.

```bash
gcloud compute public-delegated-prefixes delete NAME
```

- `--region`: Region of the public delegated prefix to operate on. Overrides the default…

Flags: `--global`

### `describe`

Describes a Compute Engine public delegated prefix.

```bash
gcloud compute public-delegated-prefixes describe NAME
```

- `--region`: Region of the public delegated prefix to operate on. Overrides the default…

Flags: `--global`

### `list`

List Google Compute Engine public delegated prefixes.

```bash
gcloud compute public-delegated-prefixes list
gcloud compute public-delegated-prefixes list
gcloud compute public-delegated-prefixes list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Updates a Compute Engine public delegated prefix.

```bash
gcloud compute public-delegated-prefixes update NAME (--announce-prefix \| --withdraw-prefix)
```

- `--announce-prefix`: Specify if the prefix will be announced. Default is false.
- `--withdraw-prefix`: Specify if the prefix will be withdrawn. Default is false.
- `--region`: Region of the public delegated prefix to operate on. Overrides the default…

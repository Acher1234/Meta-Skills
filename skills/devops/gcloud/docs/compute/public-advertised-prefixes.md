# `gcloud compute public-advertised-prefixes`

Manage public advertised prefix resources. Back to [index](index.md).

### `create`  ⚠️ write

Creates a Compute Engine public advertised prefix.

```bash
gcloud compute public-advertised-prefixes create NAME --range
```

- `--range`: IP range allocated to this public advertised prefix, in CIDR format.

Flags: `--description`, `--dns-verification-ip`, `--ipv6-access-type`, `--pdp-scope`

### `delete`  ⚠️ write

Deletes a Compute Engine public advertised prefix.

```bash
gcloud compute public-advertised-prefixes delete NAME
```

### `describe`

Describes a Compute Engine public advertised prefix.

```bash
gcloud compute public-advertised-prefixes describe NAME
```

### `list`

List Google Compute Engine public advertised prefixes.

```bash
gcloud compute public-advertised-prefixes list
gcloud compute public-advertised-prefixes list
gcloud compute public-advertised-prefixes list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Updates a Compute Engine public advertised prefix.

```bash
gcloud compute public-advertised-prefixes update NAME (--announce-prefix \| --status \| --withdraw-prefix)
```

- `--announce-prefix`: Specify if the prefix will be announced. Default is false.
- `--status`: The status of public advertised prefix. _STATUS_ must be (only one value is…
- `--withdraw-prefix`: Specify if the prefix will be withdrawn. Default is false.

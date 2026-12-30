# `gcloud dns policies`

Manage your Cloud DNS policies. Back to [index](index.md).

### `create`  ⚠️ write

Creates a new Cloud DNS policy.

```bash
gcloud dns policies create POLICY --description --networks
```

- `--description`: A description of the policy.
- `--networks`: The comma separated list of network names to associate with the policy.

Flags: `--alternative-name-servers`, `--enable-dns64-all-queries`, `--enable-inbound-forwarding`, `--enable-logging`, `--private-alternative-name-servers`

### `delete`  ⚠️ write

Deletes a Cloud DNS policy.

```bash
gcloud dns policies delete POLICY
```

### `describe`

Describes a Cloud DNS policy.

```bash
gcloud dns policies describe POLICY
```

### `list`

View the list of all your Cloud DNS policies.

```bash
gcloud dns policies list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an existing Cloud DNS policy.

```bash
gcloud dns policies update POLICY
```

Flags: `--alternative-name-servers`, `--description`, `--enable-dns64-all-queries`, `--enable-inbound-forwarding`, `--enable-logging`, `--networks`, `--private-alternative-name-servers`

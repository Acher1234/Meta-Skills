# `gcloud dns managed-zones`

Manage your Cloud DNS managed-zones. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud DNS managed-zone.

```bash
gcloud dns managed-zones create ZONE_NAME --dns-name
```

- `--dns-name`: The DNS name suffix that will be managed with the created zone.
- `--location`: Specifies the desired service location the request is sent to. Defaults to…

Flags: `--denial-of-existence`, `--description`, `--dnssec-state`, `--forwarding-targets`, `--gkeclusters`, `--ksk-algorithm`, `--ksk-key-length`, `--labels`, `--log-dns-queries`, `--managed-reverse-lookup`, `--networks`, `--private-forwarding-targets`, `--service-directory-namespace`, `--target-network`, `--target-project`, `--visibility`, `--zsk-algorithm`, `--zsk-key-length`

### `delete`  ⚠️ write

Delete an empty Cloud DNS managed-zone.

```bash
gcloud dns managed-zones delete ZONE_NAME
```

- `--location`: Specifies the desired service location the request is sent to. Defaults to…

### `describe`

View the details of a Cloud DNS managed-zone.

```bash
gcloud dns managed-zones describe ZONE
```

- `--location`: Specifies the desired service location the request is sent to. Defaults to…

### `get-iam-policy`

Get the IAM policy for a Cloud DNS managed-zone.

```bash
gcloud dns managed-zones get-iam-policy ZONE
```

### `list`

View the list of all your managed-zones.

```bash
gcloud dns managed-zones list
```

- `--location`: Specifies the desired service location the request is sent to. Defaults to…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Cloud DNS managed-zone.

```bash
gcloud dns managed-zones set-iam-policy ZONE --policy-file
```

- `--policy-file`: JSON or YAML file with the IAM policy

### `update`  ⚠️ write

Update an existing Cloud DNS managed-zone.

```bash
gcloud dns managed-zones update ZONE
```

- `--location`: Specifies the desired service location the request is sent to. Defaults to…

Flags: `--async`, `--denial-of-existence`, `--description`, `--dnssec-state`, `--forwarding-targets`, `--gkeclusters`, `--ksk-algorithm`, `--ksk-key-length`, `--log-dns-queries`, `--managed-reverse-lookup`, `--networks`, `--private-forwarding-targets`, `--target-network`, `--target-project`, `--zsk-algorithm`, `--zsk-key-length` (+3 more: `--help`)

# `gcloud network-services multicast-domain-groups`

Manage Network Services MulticastDomainGroups. Back to [index](index.md).

### `create`  ⚠️ write

Create a multicast domain group.

```bash
gcloud network-services multicast-domain-groups create MULTICAST_DOMAIN_GROUP
gcloud network-services multicast-domain-groups create my-multicast-domain-group --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`, `--description`, `--labels`

### `delete`  ⚠️ write

Delete a multicast domain group.

```bash
gcloud network-services multicast-domain-groups delete MULTICAST_DOMAIN_GROUP
gcloud network-services multicast-domain-groups delete my-multicast-domain-group --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a multicast domain group.

```bash
gcloud network-services multicast-domain-groups describe MULTICAST_DOMAIN_GROUP
gcloud network-services multicast-domain-groups describe my-multicast-domain-group --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `list`

List multicast domain groups.

```bash
gcloud network-services multicast-domain-groups list --location
gcloud network-services multicast-domain-groups list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a multicast domain group.

```bash
gcloud network-services multicast-domain-groups update MULTICAST_DOMAIN_GROUP
gcloud network-services multicast-domain-groups update my-multicast-domain-group --description="new description" --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--description`: The description for the multicast domain group.

Flags: `--async` (+3 more: `--help`)

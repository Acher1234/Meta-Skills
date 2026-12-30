# `gcloud network-services multicast-domains`

Manage Network Services MulticastDomains. Back to [index](index.md).

### `create`  ⚠️ write

Create a multicast domain.

```bash
gcloud network-services multicast-domains create MULTICAST_DOMAIN --admin-network
gcloud network-services multicast-domains create my-multicast-domain --admin-network=path_to_admin_network --connection-type=SAME_VPC --location=global
gcloud network-services multicast-domains create my-multicast-domain --admin-network=path_to_admin_network --connection-type=NCC --ncc-hub=path_to_ncc_hub --location=global
```

- `--admin-network`: The URI of the admin network to be used.
- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--connection-type`: The connection type for authorizing multicast traffic. _CONNECTION_TYPE_ must…
- `--ncc-hub`: The URI of the NCC hub to be used.

Flags: `--async`, `--description`, `--labels`, `--multicast-domain-group`, `--ull-multicast-domain`

### `delete`  ⚠️ write

Delete a multicast domain.

```bash
gcloud network-services multicast-domains delete MULTICAST_DOMAIN
gcloud network-services multicast-domains delete my-multicast-domain --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a multicast domain.

```bash
gcloud network-services multicast-domains describe MULTICAST_DOMAIN
gcloud network-services multicast-domains describe my-multicast-domain --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `list`

List multicast domains.

```bash
gcloud network-services multicast-domains list --location
gcloud network-services multicast-domains list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a multicast domain.

```bash
gcloud network-services multicast-domains update MULTICAST_DOMAIN
gcloud network-services multicast-domains update my-multicast-domain --description="new description" --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--description`: The description for the multicast domain.

Flags: `--async` (+3 more: `--help`)

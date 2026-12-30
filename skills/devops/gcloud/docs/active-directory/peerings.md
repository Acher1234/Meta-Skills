# `gcloud active-directory peerings`

Managed Microsoft AD peerings. Back to [index](index.md).

### `create`  ⚠️ write

Create a Managed Microsoft Active Directory domain peering.

```bash
gcloud active-directory peerings create PEERING --authorized-network --domain
gcloud active-directory peerings create my-peering --domain=projects/domain-project/locations/global/domains/domain.com --authorized-network=projects/network-project/global/networks/my-network
```

- `--domain`: Name of the managed Managed Microsoft AD domain you want to peer to.
- `--authorized-network`: Name of the Network that is authorized to communicate with Managed Microsoft…

Flags: `--async`

### `delete`  ⚠️ write

Delete a Managed Microsoft Active Directory domain peering.

```bash
gcloud active-directory peerings delete PEERING
gcloud active-directory peerings delete my-peering
```

Flags: `--async`

### `describe`

Describe a Managed Microsoft Active Directory domain peering.

```bash
gcloud active-directory peerings describe PEERING
gcloud active-directory peerings describe my-peering
```

### `list`

List all Managed Microsoft Active Directory domain peerings.

```bash
gcloud active-directory peerings list
gcloud active-directory peerings list --limit=5
```

- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Managed Microsoft Active Directory domain peering.

```bash
gcloud active-directory peerings update PEERING
gcloud active-directory peerings update my-peering --update-labels=l1=1,l2=2
```

- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…

Flags: `--async` (+2 more: `--help`)

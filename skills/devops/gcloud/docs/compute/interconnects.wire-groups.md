# `gcloud compute interconnects wire-groups`

Create or manipulate wire groups. Back to [index](index.md).

### `add-endpoint`  ⚠️ write

Add endpoint to a Compute Engine wire group.

```bash
gcloud compute interconnects wire-groups add-endpoint NAME --cross-site-network --endpoint-label
gcloud compute interconnects wire-groups add-endpoint example-wg               --cross-site-network=example-csn               --endpoint-label=endpoint-1
```

- `--cross-site-network`: Name of the crossSiteNetwork to operate on.
- `--endpoint-label`: The endpoint label for the wire group.

### `add-interconnect`  ⚠️ write

Add interconnect to a Compute Engine wire group.

```bash
gcloud compute interconnects wire-groups add-interconnect NAME --cross-site-network --endpoint-label --interconnect --interconnect-label --vlan-tags
gcloud compute interconnects wire-groups add-interconnect example-wg               --cross-site-network=example-csn               --endpoint-label=endpoint-1               --interconnect-label=interconnect-1               --interconnect=example-interconnect               --vlan-tags=111
```

- `--cross-site-network`: Name of the crossSiteNetwork to operate on.
- `--endpoint-label`: The endpoint label for the wire group.
- `--interconnect`: The interconnect for the wire group endpoint.
- `--interconnect-label`: The interconnect label for the wire group endpoint.
- `--vlan-tags`: The vlan tags for the interconnect on the wire group endpoint.

### `create`  ⚠️ write

Create a Compute Engine wire group.

```bash
gcloud compute interconnects wire-groups create NAME --bandwidth-allocation --bandwidth-unmetered --cross-site-network
gcloud compute interconnects wire-groups create example-wg               --cross-site-network=example-csn --bandwidth-unmetered=1
```

- `--bandwidth-allocation`: The bandwidth allocation for the wire group. _BANDWIDTH_ALLOCATION_ must be…
- `--cross-site-network`: Name of the crossSiteNetwork to operate on.
- `--bandwidth-unmetered`: The amount of unmetered bandwidth to assign to the wire group.

Flags: `--admin-enabled`, `--description`, `--fault-response`, `--validate-only`

### `delete`  ⚠️ write

Delete Compute Engine wire groups.

```bash
gcloud compute interconnects wire-groups delete NAME … --cross-site-network
gcloud compute interconnects wire-groups delete example-wg --cross-site-network=example-csn
```

- `--cross-site-network`: Name of the crossSiteNetwork to operate on.

### `describe`

Describe a Compute Engine wire group.

```bash
gcloud compute interconnects wire-groups describe NAME --cross-site-network
gcloud compute interconnects wire-groups describe example-wg --cross-site-network=example-csn
```

- `--cross-site-network`: Name of the Cross-Site Network associated with the wire group to describe.…

### `list`

List Google Compute Engine wire groups.

```bash
gcloud compute interconnects wire-groups list --cross-site-network
gcloud compute interconnects wire-groups list
gcloud compute interconnects wire-groups list --uri
```

- `--cross-site-network`: Name of the cross-site network resource for which to list wire groups.…
- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove-endpoint`  ⚠️ write

Remove endpoint from a Compute Engine wire group.

```bash
gcloud compute interconnects wire-groups remove-endpoint NAME --cross-site-network --endpoint-label
gcloud compute interconnects wire-groups remove-endpoint example-wg               --cross-site-network=example-csn               --endpoint-label=endpoint-1
```

- `--cross-site-network`: Name of the Cross-Site Network resource from which the wire group endpoint is…
- `--endpoint-label`: Endpoint label identifying the specific endpoint to remove from the…

### `remove-interconnect`  ⚠️ write

Remove interconnect from a wire group.

```bash
gcloud compute interconnects wire-groups remove-interconnect NAME --cross-site-network --endpoint-label --interconnect-label
gcloud compute interconnects wire-groups remove-interconnect example-wg --cross-site-network=example-csn               --endpoint-label=endpoint-1               --interconnect-label=example-interconnect
```

- `--cross-site-network`: Name of the Cross-Site Network resource that contains the wire group being…
- `--endpoint-label`: Endpoint label of the wire group identifying the specific endpoint from which…
- `--interconnect-label`: The interconnect label for the wire group endpoint.

### `update`  ⚠️ write

Update a Compute Engine wire group.

```bash
gcloud compute interconnects wire-groups update NAME --cross-site-network
gcloud compute interconnects wire-groups update example-wg --cross-site-network=example-csn --no-admin-enabled
gcloud compute interconnects wire-groups update example-wg --cross-site-network=example-csn --bandwidth-unmetered=5
```

- `--cross-site-network`: Name of the cross-site network containing the wire group to be updated. This…
- `--bandwidth-unmetered`: The amount of unmetered bandwidth to assign to the wire group.

Flags: `--admin-enabled`, `--bandwidth-allocation`, `--description`, `--fault-response`, `--validate-only`

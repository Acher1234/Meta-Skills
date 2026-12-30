# `gcloud compute interconnects attachments l2-forwarding`

Create or manipulate dedicated interconnect attachments. Back to [index](index.md).

### `add-mapping`  ⚠️ write

Add new vlan to ip mapping rule to an L2-forwarding attachment.

```bash
gcloud compute interconnects attachments l2-forwarding add-mapping NAME --vlan-key
```

- `--vlan-key`: Desired VLAN key for L2 forwarding mapping for the attachment. If not…
- `--region`: Region of the interconnect attachment to patch. If not specified, you might be…

Flags: `--appliance-ip-address`, `--appliance-name`, `--inner-vlan-to-appliance-mappings`

### `create`  ⚠️ write

Create a Compute Engine L2 forwarding interconnect attachment.

```bash
gcloud compute interconnects attachments l2-forwarding create NAME --geneve-vni --interconnect --network --tunnel-endpoint-ip-address
```

- `--geneve-vni`: A VNI identier for Geneve header, as defined in…
- `--interconnect`: The interconnect for the interconnect attachment
- `--network`: The Google Network to use for L2 forwarding.
- `--tunnel-endpoint-ip-address`: A single IPv4 or IPv6 address. This address will be used as the source IP…
- `--region`: Region of the interconnect attachment to create. If not specified, you might…

Flags: `--bandwidth`, `--default-appliance-ip-address`, `--description`, `--enable-admin`, `--mtu`, `--resource-manager-tags`

### `describe-mapping`

Describe a Compute Engine L2 forwarding interconnect attachment.

```bash
gcloud compute interconnects attachments l2-forwarding describe-mapping NAME --vlan-key
```

- `--vlan-key`: Desired VLAN key for L2 forwarding mapping for the attachment. If not…
- `--region`: Region of the interconnect attachment to describe. If not specified, you might…

### `list-mapping`

List Google Compute Engine interconnect attachments.

```bash
gcloud compute interconnects attachments l2-forwarding list-mapping NAME
gcloud compute interconnects attachments l2-forwarding list-mapping
gcloud compute interconnects attachments l2-forwarding list-mapping --uri
```

- `--region`: Region of the interconnect attachment to describe. If not specified, you might…
- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove-mapping`  ⚠️ write

Remove vlan to ip mapping rule to an L2-forwarding attachment.

```bash
gcloud compute interconnects attachments l2-forwarding remove-mapping NAME --vlan-key
```

- `--vlan-key`: Desired VLAN key for L2 forwarding mapping for the attachment. If not…
- `--region`: Region of the interconnect attachment to create. If not specified, you might…

### `update`  ⚠️ write

Update a Compute Engine L2 forwarding interconnect attachment.

```bash
gcloud compute interconnects attachments l2-forwarding update NAME
```

- `--region`: Region of the interconnect attachment to patch. If not specified, you might be…

Flags: `--bandwidth`, `--default-appliance-ip-address`, `--description`, `--enable-admin`, `--geneve-vni`, `--mtu`

### `update-mapping`  ⚠️ write

Update vlan to ip mapping rule to an L2-forwarding attachment.

```bash
gcloud compute interconnects attachments l2-forwarding update-mapping NAME --vlan-key
```

- `--vlan-key`: Desired VLAN key for L2 forwarding mapping for the attachment. If not…
- `--region`: Region of the interconnect attachment to create. If not specified, you might…

Flags: `--appliance-ip-address`, `--appliance-name`, `--inner-vlan-to-appliance-mappings`

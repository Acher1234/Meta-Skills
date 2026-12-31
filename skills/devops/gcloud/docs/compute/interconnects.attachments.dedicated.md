# `gcloud compute interconnects attachments dedicated`

Create or manipulate dedicated interconnect attachments. Back to [index](index.md).

### `create`  ⚠️ write

Create a Compute Engine dedicated interconnect attachment.

```bash
gcloud compute interconnects attachments dedicated create NAME --interconnect --router
```

- `--interconnect`: The interconnect for the interconnect attachment
- `--router`: Google Cloud Router to use for dynamic routing.
- `--region`: Region of the interconnect attachment to create. If not specified, you might…

Flags: `--bandwidth`, `--candidate-cloud-router-ip-address`, `--candidate-cloud-router-ipv6-address`, `--candidate-customer-router-ip-address`, `--candidate-customer-router-ipv6-address`, `--candidate-ipv6-subnets`, `--candidate-subnets`, `--cloud-router-ipv6-interface-id`, `--customer-router-ipv6-interface-id`, `--description`, `--enable-admin`, `--encryption`, `--ipsec-internal-addresses`, `--mtu`, `--resource-manager-tags`, `--stack-type`, `--subnet-length`, `--vlan`

### `update`  ⚠️ write

Update a Compute Engine dedicated interconnect attachment.

```bash
gcloud compute interconnects attachments dedicated update NAME
```

- `--region`: Region of the interconnect attachment to patch. If not specified, you might be…

Flags: `--bandwidth`, `--candidate-cloud-router-ipv6-address`, `--candidate-customer-router-ipv6-address`, `--candidate-ipv6-subnets`, `--cloud-router-ipv6-interface-id`, `--customer-router-ipv6-interface-id`, `--description`, `--enable-admin`, `--interconnect`, `--mtu`, `--stack-type`

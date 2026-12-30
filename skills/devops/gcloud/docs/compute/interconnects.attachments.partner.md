# `gcloud compute interconnects attachments partner`

Create or manipulate partner interconnect attachments. Back to [index](index.md).

### `create`  ⚠️ write

Create a Compute Engine partner interconnect attachment.

```bash
gcloud compute interconnects attachments partner create NAME --edge-availability-domain --router
```

- `--edge-availability-domain`: Desired edge availability domain for this attachment: `availability-domain-1`,…
- `--router`: Google Cloud Router to use for dynamic routing.
- `--region`: Region of the interconnect attachment to create. If not specified, you might…

Flags: `--candidate-cloud-router-ip-address`, `--candidate-cloud-router-ipv6-address`, `--candidate-customer-router-ip-address`, `--candidate-customer-router-ipv6-address`, `--description`, `--enable-admin`, `--encryption`, `--ipsec-internal-addresses`, `--mtu`, `--resource-manager-tags`, `--stack-type`

### `update`  ⚠️ write

Update a Compute Engine partner interconnect attachment.

```bash
gcloud compute interconnects attachments partner update NAME
```

- `--region`: Region of the interconnect attachment to patch. If not specified, you might be…

Flags: `--candidate-cloud-router-ipv6-address`, `--candidate-customer-router-ipv6-address`, `--description`, `--enable-admin`, `--mtu`, `--stack-type`

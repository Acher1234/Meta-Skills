# `gcloud edge-cloud networking interconnects attachments dedicated`

Manage Distributed Cloud Edge Network dedicated interconnect attachments. Back to [index](index.md).

### `create`  ⚠️ write

Create a Distributed Cloud Edge Network interconnect attachment.

```bash
gcloud edge-cloud networking interconnects attachments dedicated create INTERCONNECT_ATTACHMENT --interconnect
gcloud edge-cloud networking interconnects attachments dedicated create my-attachment --location=us-central1 --zone=us-central1-edge-den1 --interconnect=INTERCONNECT-LINK1 --network=my-edge-network --vlan-id=200 --mtu=1500
```

- `--interconnect`: The underlying interconnect object that this attachment's traffic will…
- `--location`: The global location name. To set the `location` attribute: * provide the…
- `--zone`: The name of the Google Distributed Cloud Edge zone. To set the `zone`…
- `--network`: The network to use for dynamic routing.
- `--vlan-id`: The ID of the vlan to tag the subnetwork. Default value is 0.

Flags: `--async`, `--description`, `--labels`, `--mtu`

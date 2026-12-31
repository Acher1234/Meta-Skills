# `gcloud network-security dns-threat-detectors`

Manage Dns Threat Detector resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a DnsThreatDetector resource.

```bash
gcloud network-security dns-threat-detectors create DNS_THREAT_DETECTOR --provider
gcloud network-security dns-threat-detectors create --location=global --provider=infoblox my-dns-threat-detector
```

- `--provider`: The provider used for DNS threat analysis. _PROVIDER_ must be (only one value…
- `--location`: The location id of the dnsThreatDetector resource. To set the `location`…

Flags: `--excluded-networks`, `--labels`

### `delete`  ⚠️ write

Delete a DnsThreatDetector resource.

```bash
gcloud network-security dns-threat-detectors delete DNS_THREAT_DETECTOR
gcloud network-security dns-threat-detectors delete --location=global my-dns-threat-detector
```

- `--location`: The location id of the dnsThreatDetector resource. To set the `location`…

### `describe`

Describe a DnsThreatDetector resource.

```bash
gcloud network-security dns-threat-detectors describe DNS_THREAT_DETECTOR
gcloud network-security dns-threat-detectors describe --location=global my-dns-threat-detector
```

- `--location`: The location id of the dnsThreatDetector resource. To set the `location`…

### `list`

List DnsThreatDetector resources.

```bash
gcloud network-security dns-threat-detectors list --location
gcloud network-security dns-threat-detectors list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a DnsThreatDetector resource.

```bash
gcloud network-security dns-threat-detectors update DNS_THREAT_DETECTOR
gcloud network-security dns-threat-detectors update --location=global --add-excluded-networks=projects/.../global/networks/my-excluded-network my-dns-threat-detector
```

- `--location`: The location id of the dnsThreatDetector resource. To set the `location`…
- `--add-excluded-networks`: IDs of the networks or fully qualified identifiers for the networks. To set…

Flags: `--excluded-networks`, `--labels`, `--provider` (+5 more: `--help`)

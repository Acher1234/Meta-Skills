# `gcloud network-security firewall-endpoints wildfire-verdict-change-requests`

Manage WildFire Verdict Change Requests. Back to [index](index.md).

### `create`  ⚠️ write

Create a WildFire Verdict Change Request.

```bash
gcloud network-security firewall-endpoints wildfire-verdict-change-requests create --comment --endpoint --hash --verdict
gcloud network-security firewall-endpoints wildfire-verdict-change-requests create --endpoint=organizations/ORGANIZATION_ID/locations/us-central1-a/firewallEndpoints/my-endpoint --hash=deadbeef --verdict=malware --comment="bad file"
gcloud network-security firewall-endpoints wildfire-verdict-change-requests create --endpoint=projects/my-project/locations/us-central1-a/firewallEndpoints/my-endpoint --hash=deadbeef --verdict=malware --comment="bad file"
```

- `--endpoint`: ID of the endpoint or fully qualified identifier for the endpoint. To set the…
- `--hash`: The hash of the file to submit a verdict change request for.
- `--verdict`: The verdict being requested for the file.
- `--comment`: The comment to be added to the verdict change request. Max length 2048…
- `--location`: Location of the endpoint

Flags: `--organization`, `--zone`

### `get`

Get a WildFire Verdict Change Request.

```bash
gcloud network-security firewall-endpoints wildfire-verdict-change-requests get NAME --endpoint
gcloud network-security firewall-endpoints wildfire-verdict-change-requests get req-123 --endpoint=organizations/ORGANIZATION_ID/locations/us-central1-a/firewallEndpoints/my-endpoint
gcloud network-security firewall-endpoints wildfire-verdict-change-requests get req-123 --endpoint=projects/my-project/locations/us-central1-a/firewallEndpoints/my-endpoint
```

- `--endpoint`: ID of the endpoint or fully qualified identifier for the endpoint. To set the…
- `--location`: Location of the endpoint
- `--zone`: Zone of the endpoint. To set the `zone` attribute: * provide the argument…

Flags: `--organization`

### `list`

List WildFire Verdict Change Requests.

```bash
gcloud network-security firewall-endpoints wildfire-verdict-change-requests list --endpoint
gcloud network-security firewall-endpoints wildfire-verdict-change-requests list --endpoint=organizations/ORGANIZATION_ID/locations/us-central1-a/firewallEndpoints/my-endpoint
gcloud network-security firewall-endpoints wildfire-verdict-change-requests list --endpoint=projects/my-project/locations/us-central1-a/firewallEndpoints/my-endpoint
```

- `--endpoint`: ID of the endpoint or fully qualified identifier for the endpoint. To set the…
- `--location`: Location of the endpoint
- `--zone`: Zone of the endpoint. To set the `zone` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--organization`, `--page-size`, `--sort-by`, `--uri`

# `gcloud network-security firewall-endpoints`

Create and manage Firewall Plus endpoints. Back to [index](index.md).

### `create`  ⚠️ write

Create a Firewall Plus endpoint.

```bash
gcloud network-security firewall-endpoints create FIREWALL_ENDPOINT
gcloud network-security firewall-endpoints create my-endpoint --zone=us-central1-a --organization=1234
```

- `--location`: Location of the endpoint
- `--zone`: Zone of the firewall endpoint. To set the `zone` attribute: * provide the…
- `--organization`: Organization ID of the firewall endpoint. To set the `organization` attribute:…

Flags: `--async`, `--billing-project`, `--block-partial-http`, `--content-cloud-region`, `--description`, `--enable-jumbo-frames`, `--enable-wildfire`, `--enable-wildfire-analysis-logging`, `--labels`, `--max-wait`, `--wildfire-analysis-action`, `--wildfire-analysis-timeout`, `--wildfire-lookup-action`, `--wildfire-lookup-timeout`, `--wildfire-region`

### `delete`  ⚠️ write

Delete a Firewall Plus endpoint.

```bash
gcloud network-security firewall-endpoints delete FIREWALL_ENDPOINT
gcloud network-security firewall-endpoints delete my-endpoint --zone=us-central1-a --organization=1234
gcloud network-security firewall-endpoints delete organizations/ORGANIZATION_ID/locations/us-central1-a/firewallEndpoints/my-endpoint
```

- `--location`: Location of the endpoint
- `--zone`: Zone of the firewall endpoint. To set the `zone` attribute: * provide the…
- `--organization`: Organization ID of the firewall endpoint. To set the `organization` attribute:…

Flags: `--async`, `--max-wait`

### `describe`

Describe a Firewall Plus endpoint.

```bash
gcloud network-security firewall-endpoints describe FIREWALL_ENDPOINT
gcloud network-security firewall-endpoints describe my-endpoint --zone=us-central1-a --organization=1234
gcloud network-security firewall-endpoints describe organizations/ORGANIZATION_ID/locations/us-central1-a/firewallEndpoints/my-endpoint
```

- `--location`: Location of the endpoint
- `--zone`: Zone of the firewall endpoint. To set the `zone` attribute: * provide the…
- `--organization`: Organization ID of the firewall endpoint. To set the `organization` attribute:…

### `list`

List Firewall Plus endpoints.

```bash
gcloud network-security firewall-endpoints list
gcloud network-security firewall-endpoints list --organization=1234
```

- `--location`: The location for a list operation
- `--zone`: The zone for a list operation
- `--organization`: The organization for a list operation

Flags: `--filter`, `--limit`, `--page-size`, `--project`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Firewall Plus endpoint.

```bash
gcloud network-security firewall-endpoints update FIREWALL_ENDPOINT
gcloud network-security firewall-endpoints update my-endpoint --zone=us-central1-a --organization=1234 --update-labels=k1=v1,k2=v2
gcloud network-security firewall-endpoints update my-endpoint --zone=us-central1-a --organization=1234 --remove-labels=k3,k4
```

- `--location`: Location of the endpoint
- `--zone`: Zone of the firewall endpoint. To set the `zone` attribute: * provide the…
- `--organization`: Organization ID of the firewall endpoint. To set the `organization` attribute:…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags: `--async`, `--block-partial-http`, `--content-cloud-region`, `--description`, `--enable-wildfire`, `--enable-wildfire-analysis-logging`, `--max-wait`, `--wildfire-analysis-action`, `--wildfire-analysis-timeout`, `--wildfire-lookup-action`, `--wildfire-lookup-timeout`, `--wildfire-region` (+2 more: `--help`)

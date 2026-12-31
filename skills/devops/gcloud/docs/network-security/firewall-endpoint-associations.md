# `gcloud network-security firewall-endpoint-associations`

Create and manage Firewall Plus endpoint associations. Back to [index](index.md).

### `create`  ⚠️ write

Create a Firewall Plus endpoint association.

```bash
gcloud network-security firewall-endpoint-associations create [ASSOCIATION_ID] --endpoint (--location \| --zone) --network
gcloud network-security firewall-endpoint-associations create --network=projects/my-project/networks/global/myNetwork --endpoint=organizations/ORGANIZATION_ID/locations/us-central1-a/firewallEndpoints/my-endpoint  --zone=us-central1-a  --project=my-project
```

- `--location`: Location of the firewall endpoint association
- `--zone`: Zone of the firewall endpoint association
- `--network`: ID of the network or fully qualified identifier for the network. To set the…
- `--endpoint`: ID of the firewall endpoint or fully qualified identifier for the firewall…

Flags: `--async`, `--endpoint-zone`, `--labels`, `--max-wait`, `--organization`, `--tls-inspection-policy`, `--tls-inspection-policy-project`, `--tls-inspection-policy-region`

### `delete`  ⚠️ write

Delete a Firewall Plus endpoint association.

```bash
gcloud network-security firewall-endpoint-associations delete FIREWALL_ENDPOINT_ASSOCIATION
gcloud network-security firewall-endpoint-associations delete my-assoc --zone=us-central1-a --project=my-project
gcloud network-security firewall-endpoint-associations delete projects/my-project/locations/us-central1-a/firewallEndpointAssociations/my-association
```

- `--location`: Location of the firewall endpoint association
- `--zone`: Zone of the firewall endpoint association. To set the `zone` attribute: *…

Flags: `--async`, `--max-wait`

### `describe`

Describe a Firewall Plus endpoint association.

```bash
gcloud network-security firewall-endpoint-associations describe FIREWALL_ENDPOINT_ASSOCIATION
gcloud network-security firewall-endpoint-associations describe my-association --zone=us-central1-a --project=my-project
gcloud network-security firewall-endpoint-associations describe projects/my-project/locations/us-central1-a/firewallEndpointAssociations/my-association
```

- `--location`: Location of the firewall endpoint association
- `--zone`: Zone of the firewall endpoint association. To set the `zone` attribute: *…

### `list`

List Firewall Plus endpoint associations.

```bash
gcloud network-security firewall-endpoint-associations list
gcloud network-security firewall-endpoint-associations list --zone=us-central1-a --project=my-project
gcloud network-security firewall-endpoint-associations list --project=my-project
```

- `--location`: Location of the firewall endpoint association
- `--zone`: Zone of the firewall endpoint association

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Firewall Plus endpoint association.

```bash
gcloud network-security firewall-endpoint-associations update FIREWALL_ENDPOINT_ASSOCIATION
gcloud network-security firewall-endpoint-associations update my-assoc --zone=us-central1-a --project=my-proj --update-labels=k1=v1,k2=v2
gcloud network-security firewall-endpoint-associations update my-assoc --zone=us-central1-a --project=my-proj --remove-labels=k3,k4
```

- `--location`: Location of the firewall endpoint association
- `--zone`: Zone of the firewall endpoint association. To set the `zone` attribute: *…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags: `--async`, `--disabled`, `--max-wait`, `--tls-inspection-policy`, `--tls-inspection-policy-project`, `--tls-inspection-policy-region` (+2 more: `--help`)

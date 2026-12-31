# `gcloud ai semantic-governance-policy-engine`

Manage Vertex AI Semantic Governance Policy engine. Back to [index](index.md).

### `deprovision`  ⚠️ write

Deprovision the semantic governance policy engine.

```bash
gcloud ai semantic-governance-policy-engine deprovision --location
gcloud ai semantic-governance-policy-engine deprovision --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--async`

### `describe`

Describe the semantic governance policy engine config.

```bash
gcloud ai semantic-governance-policy-engine describe --location
gcloud ai semantic-governance-policy-engine describe --location=us-central1
```

- `--location`: Cloud location of the semantic governance policy engine.

### `update`  ⚠️ write

Update the semantic governance policy engine config.

```bash
gcloud ai semantic-governance-policy-engine update --location
gcloud ai semantic-governance-policy-engine update --location=us-central1 --gateway-config=name=my-gateway,network=my-network,subnetwork=my-subnetwork,dns-zone-name=my-zone.example.com.
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--gateway-config`: Configuration for a single gateway. The value is a comma-separated list of…

Flags: `--async`

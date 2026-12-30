# `gcloud ai semantic-governance-policies`

Manage Vertex AI Semantic Governance Policy resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new semantic governance policy.

```bash
gcloud ai semantic-governance-policies create POLICY --agent --display-name --natural-language-constraint
gcloud ai semantic-governance-policies create my-policy --location=us-central1 --display-name="My Policy" --natural-language-constraint="constraint" --agent="agent-name"
```

- `--display-name`: The user-defined name of the semantic governance policy.
- `--natural-language-constraint`: The natural language constraint of the semantic governance policy.
- `--agent`: The name of the agent in Agent Registry that is affected by this policy.
- `--location`: The location to create the policy in. To set the `location` attribute: *…

Flags: `--agent-response-denial-message`, `--async`, `--description`, `--ignore-conflicts`, `--mcp-tools`

### `delete`  ⚠️ write

Delete a semantic governance policy.

```bash
gcloud ai semantic-governance-policies delete POLICY
gcloud ai semantic-governance-policies delete my-policy --location=us-central1
```

- `--location`: The location containing the policy. To set the `location` attribute: * provide…

Flags: `--async`, `--etag`

### `describe`

Describe a semantic governance policy.

```bash
gcloud ai semantic-governance-policies describe POLICY
gcloud ai semantic-governance-policies describe my-policy --location=us-central1
```

- `--location`: The location containing the policy. To set the `location` attribute: * provide…

### `list`

List semantic governance policies.

```bash
gcloud ai semantic-governance-policies list --location
gcloud ai semantic-governance-policies list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update a semantic governance policy.

```bash
gcloud ai semantic-governance-policies update POLICY
gcloud ai semantic-governance-policies update my-policy --location=us-central1 --display-name="New display name"
```

- `--location`: The location to update the policy in. To set the `location` attribute: *…
- `--display-name`: The user-defined name of the semantic governance policy.

Flags: `--agent`, `--agent-response-denial-message`, `--async`, `--description`, `--etag`, `--ignore-conflicts`, `--mcp-tools`, `--natural-language-constraint`

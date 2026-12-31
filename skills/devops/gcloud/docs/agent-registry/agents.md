# `gcloud agent-registry agents`

Manage Agent resources. Back to [index](index.md).

### `describe`

Get details of an agent.

```bash
gcloud agent-registry agents describe AGENT
gcloud agent-registry agents describe my-agent --location=us-central1
```

- `--location`: The location id of the agent resource. To set the `location` attribute: *…

### `list`

List accessible agents.

```bash
gcloud agent-registry agents list --location
gcloud agent-registry agents list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `search`

Search for agents matching a query.

```bash
gcloud agent-registry agents search --location
gcloud agent-registry agents search --location=us-central1 --search-string="displayName:Gemini Enterprise Core Assistant"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--search-string`: Search criteria used to select the Agents to return. If no search criteria is…

Flags: `--page-size`, `--page-token`

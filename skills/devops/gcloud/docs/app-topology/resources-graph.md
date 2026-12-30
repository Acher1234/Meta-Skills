# `gcloud app-topology resources-graph`

Query and generate resource topology graphs. Back to [index](index.md).

### `generate`  ⚠️ write

Generate a resource topology graph.

```bash
gcloud app-topology resources-graph generate --domains
gcloud app-topology resources-graph generate --domains=SRE
gcloud app-topology resources-graph generate --domains=SRE,DEVOPS                 --pattern='{"starting_node": {"label_matcher_expr": "AppHub"}'
```

- `--domains`: List of App Topology domains to include in the topology query (e.g., SRE,…
- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--pattern`: A GraphPattern query filter definition in proto3 YAML/JSON string format.

Flags: `--pattern-file`

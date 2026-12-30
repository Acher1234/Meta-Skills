# `gcloud apihub locations`

Location-scoped operations for API Hub. Back to [index](index.md).

### `configure-and-deploy-server`  ⚠️ write

Configure and deploy an API Hub server.

```bash
gcloud apihub locations configure-and-deploy-server LOCATION
gcloud apihub locations configure-and-deploy-server us-central1 --project=my-project --mcp-tools='tool-id=greet,description=Greet the user,operation=projects/my-project/locations/us-central1/apis/hello/versions/v1/operations/greet' --apigee-x-environment=eval --apigee-x-proxy=mcp-discovery-server --apigee-x-target-project=my-apigee-project
gcloud apihub locations configure-and-deploy-server us-central1 --project=my-project --mcp-tools-from-file=tools.yaml --apigee-x-environment=eval --apigee-x-proxy=mcp-discovery-server --apigee-x-target-project=my-apigee-project
```

- `--mcp-tools`: A tool to expose on the MCP server. Repeatable. Each value is a…
- `--apigee-x-environment`: The specific Apigee X environment where the server will be deployed.
- `--apigee-x-proxy`: Name identifying the proxy resource in Apigee X. Standard alphanumeric format…
- `--apigee-x-target-project`: The runtime project that hosts the Apigee X organization. This must be one of…
- `--mcp-tools-from-file`: Path to a YAML or JSON file containing a list of MCP tools. Each list item…

Flags: `--apigee-x-proxy-description`, `--apigee-x-proxy-display-name`, `--async`

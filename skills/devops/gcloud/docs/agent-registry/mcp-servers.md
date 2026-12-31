# `gcloud agent-registry mcp-servers`

Manage Mcp Server resources. Back to [index](index.md).

### `describe`

Get details of an MCP server.

```bash
gcloud agent-registry mcp-servers describe MCP_SERVER
gcloud agent-registry mcp-servers describe my-mcp-server --location=us-central1
```

- `--location`: The location id of the mcpServer resource. To set the `location` attribute: *…

### `list`

List registered MCP servers.

```bash
gcloud agent-registry mcp-servers list --location
gcloud agent-registry mcp-servers list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `search`

Search MCP servers matching criteria.

```bash
gcloud agent-registry mcp-servers search --location
gcloud agent-registry mcp-servers search --location=us-central1 --search-string="name:tool*"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--search-string`: Search criteria used to select the MCP Servers to return. If no search…

Flags: `--page-size`, `--page-token`

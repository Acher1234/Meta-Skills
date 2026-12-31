# `gcloud network-management vpc-flow-logs-configs`

Manage the VPC Flow Logs configurations. Back to [index](index.md).

### `create`  ⚠️ write

Creates a new VPC Flow Logs configuration.

```bash
gcloud network-management vpc-flow-logs-configs create VPC_FLOW_LOGS_CONFIG
gcloud network-management vpc-flow-logs-configs create my-config --location=global --organization=<my-org-number>
gcloud network-management vpc-flow-logs-configs create my-config --location=global --interconnect-attachment="projects/{project_id}/regions/{region}/interconnectAttachments/{interconnect_attachment_id}"
```

- `--location`: The location id of the vpcFlowLogsConfig resource. To set the `location`…
- `--organization`: The organization id of the vpcFlowLogsConfig resource. To set the…
- `--interconnect-attachment`: Traffic will be logged from the Interconnect Attachment. Format:…

Flags: `--aggregation-interval`, `--async`, `--connection-logging`, `--cross-project-metadata`, `--description`, `--filter-expr`, `--flow-sampling`, `--labels`, `--metadata`, `--metadata-fields`, `--network`, `--state`, `--subnet`, `--vpn-tunnel`

### `delete`  ⚠️ write

Deletes the specified VPC Flow Logs configuration.

```bash
gcloud network-management vpc-flow-logs-configs delete VPC_FLOW_LOGS_CONFIG
gcloud network-management vpc-flow-logs-configs delete my-config --location=global --organization=<my-org-number>
gcloud network-management vpc-flow-logs-configs delete my-config --location=global
```

- `--location`: The location id of the vpcFlowLogsConfig resource. To set the `location`…
- `--organization`: The organization id of the vpcFlowLogsConfig resource. To set the…

Flags: `--async`

### `describe`

Describe the details of a specific VPC Flow Logs configuration.

```bash
gcloud network-management vpc-flow-logs-configs describe VPC_FLOW_LOGS_CONFIG
gcloud network-management vpc-flow-logs-configs describe my-config --location=global --organization=<my-org-number>
gcloud network-management vpc-flow-logs-configs describe my-config --location=global
```

- `--location`: The location id of the vpcFlowLogsConfig resource. To set the `location`…
- `--organization`: The organization id of the vpcFlowLogsConfig resource. To set the…

### `list`

List all VPC Flow Logs configurations.

```bash
gcloud network-management vpc-flow-logs-configs list --location
gcloud network-management vpc-flow-logs-configs list --location=global
gcloud network-management vpc-flow-logs-configs list --location=global --filter="state:ENABLED"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--organization`, `--page-size`, `--sort-by`, `--uri`

### `query-org-vpc-flow-logs-configs`  ⚠️ write

Fetch all organization-level VPC Flow Logs configurations associated with the project.

```bash
gcloud network-management vpc-flow-logs-configs query-org-vpc-flow-logs-configs --location
gcloud network-management vpc-flow-logs-configs query-org-vpc-flow-logs-configs --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `show-effective-flow-logs-configs`  ⚠️ write

Show all effective VPC Flow Logs configurations for a resource.

```bash
gcloud network-management vpc-flow-logs-configs show-effective-flow-logs-configs --location --resource
gcloud network-management vpc-flow-logs-configs show-effective-flow-logs-configs --location=global --resource="projects/my-project/global/networks/my-network"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--resource`: The resource to get the effective VPC Flow Logs configuration for. The…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Updates one or more fields in an existing VPC Flow Logs configuration.

```bash
gcloud network-management vpc-flow-logs-configs update VPC_FLOW_LOGS_CONFIG
gcloud network-management vpc-flow-logs-configs update my-config --location=global --organization=<my-org-number> --state=DISABLED
gcloud network-management vpc-flow-logs-configs update my-config --location=global --state=DISABLED
```

- `--location`: The location id of the vpcFlowLogsConfig resource. To set the `location`…
- `--organization`: The organization id of the vpcFlowLogsConfig resource. To set the…
- `--state`: The state of the VPC Flow Log configuration. Default value is ENABLED. When…

Flags: `--aggregation-interval`, `--async`, `--connection-logging`, `--cross-project-metadata`, `--description`, `--filter-expr`, `--flow-sampling`, `--interconnect-attachment`, `--labels`, `--metadata`, `--metadata-fields`, `--network`, `--subnet`, `--vpn-tunnel` (+6 more: `--help`)

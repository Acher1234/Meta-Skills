# `gcloud monitoring uptime`

Manage Cloud Monitoring uptime checks and synthetic monitors. Back to [index](index.md).

### `create`  ⚠️ write

Create a new uptime check or synthetic monitor.

```bash
gcloud monitoring uptime create DISPLAY_NAME (--synthetic-target)
gcloud monitoring uptime create DISPLAY_NAME --resource-type=uptime-url
gcloud monitoring uptime create SYNTHETIC_MONITOR_NAME
```

- `--synthetic-target`: The target of the Synthetic Monitor. This is the fully qualified GCFv2…
- `--resource-type`: Type of monitored resource, defaults to `uptime-url`. _RESOURCE_TYPE_ must be…

Flags: `--body`, `--content-type`, `--custom-content-type`, `--group-id`, `--group-type`, `--headers`, `--json-path`, `--json-path-matcher-type`, `--mask-headers`, `--matcher-content`, `--matcher-type`, `--password`, `--path`, `--period`, `--pings-count`, `--port`, `--protocol`, `--regions`, `--request-method`, `--resource-labels` (+7 more: `--help`)

### `delete`  ⚠️ write

Delete an uptime check or synthetic monitor.

```bash
gcloud monitoring uptime delete CHECK_ID
gcloud monitoring uptime delete CHECK_ID
```

### `describe`

Describe an uptime check or synthetic monitor.

```bash
gcloud monitoring uptime describe CHECK_ID
gcloud monitoring uptime describe CHECK_ID
```

### `list-configs`

List uptime checks and synthetic monitors.

```bash
gcloud monitoring uptime list-configs
gcloud monitoring uptime list-configs
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list-ips`

List uptime check server ips.

```bash
gcloud monitoring uptime list-ips
gcloud monitoring uptime list-ips
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an existing uptime check or synthetic monitor.

```bash
gcloud monitoring uptime update CHECK_ID
gcloud monitoring uptime update CHECK_ID --period=5 --timeout=30
```

- `--period`: The time between uptime check or synthetic monitor executions in minutes,…
- `--timeout`: The maximum amount of time in seconds to wait for the request to complete,…

Flags: `--body`, `--content-type`, `--custom-content-type`, `--display-name`, `--json-path`, `--json-path-matcher-type`, `--mask-headers`, `--matcher-content`, `--matcher-type`, `--password`, `--path`, `--pings-count`, `--port`, `--request-method`, `--service-agent-auth`, `--set-regions`, `--set-status-classes`, `--set-status-codes`, `--username`, `--validate-ssl` (+15 more: `--help`)

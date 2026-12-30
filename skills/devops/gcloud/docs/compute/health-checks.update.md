# `gcloud compute health-checks update`

Update health checks for load balanced instances. Back to [index](index.md).

### `grpc`  ⚠️ write

Update a gRPC health check.

```bash
gcloud compute health-checks update grpc NAME
```

- `--region`: Region of the gRPC health check to update. If not specified, you might be…

Flags: `--check-interval`, `--description`, `--enable-logging`, `--global`, `--grpc-service-name`, `--healthy-threshold`, `--port`, `--timeout`, `--unhealthy-threshold`, `--use-serving-port`

### `grpc-with-tls`  ⚠️ write

Update a gRPC with TLS health check.

```bash
gcloud compute health-checks update grpc-with-tls NAME
```

- `--region`: Region of the gRPC with TLS health check to update. If not specified, you…

Flags: `--check-interval`, `--description`, `--enable-logging`, `--global`, `--grpc-service-name`, `--healthy-threshold`, `--port`, `--timeout`, `--unhealthy-threshold`, `--use-serving-port`

### `http`  ⚠️ write

Update a HTTP health check.

```bash
gcloud compute health-checks update http NAME
```

- `--region`: Region of the HTTP health check to update. If not specified, you might be…

Flags: `--check-interval`, `--description`, `--enable-logging`, `--global`, `--healthy-threshold`, `--host`, `--port`, `--port-name`, `--proxy-header`, `--request-path`, `--response`, `--source-regions`, `--timeout`, `--unhealthy-threshold`, `--use-serving-port`

### `http2`  ⚠️ write

Update a HTTP2 health check.

```bash
gcloud compute health-checks update http2 NAME
gcloud compute health-checks update http2 my-health-check-name --check-interval=10s
```

- `--region`: Region of the HTTP2 health check to update. If not specified, you might be…
- `--check-interval`: How often to perform a health check for an instance. For example, specifying…

Flags: `--description`, `--enable-logging`, `--global`, `--healthy-threshold`, `--host`, `--port`, `--port-name`, `--proxy-header`, `--request-path`, `--response`, `--timeout`, `--unhealthy-threshold`, `--use-serving-port`

### `https`  ⚠️ write

Update a HTTPS health check.

```bash
gcloud compute health-checks update https NAME
```

- `--region`: Region of the HTTPS health check to update. If not specified, you might be…

Flags: `--check-interval`, `--description`, `--enable-logging`, `--global`, `--healthy-threshold`, `--host`, `--port`, `--port-name`, `--proxy-header`, `--request-path`, `--response`, `--source-regions`, `--timeout`, `--unhealthy-threshold`, `--use-serving-port`

### `ssl`  ⚠️ write

Update a SSL health check.

```bash
gcloud compute health-checks update ssl NAME
```

- `--region`: Region of the SSL health check to update. If not specified, you might be…

Flags: `--check-interval`, `--description`, `--enable-logging`, `--global`, `--healthy-threshold`, `--port`, `--port-name`, `--proxy-header`, `--request`, `--response`, `--timeout`, `--unhealthy-threshold`, `--use-serving-port`

### `tcp`  ⚠️ write

Update a TCP health check.

```bash
gcloud compute health-checks update tcp NAME
```

- `--region`: Region of the TCP health check to update. If not specified, you might be…

Flags: `--check-interval`, `--description`, `--enable-logging`, `--global`, `--healthy-threshold`, `--port`, `--port-name`, `--proxy-header`, `--request`, `--response`, `--source-regions`, `--timeout`, `--unhealthy-threshold`, `--use-serving-port`

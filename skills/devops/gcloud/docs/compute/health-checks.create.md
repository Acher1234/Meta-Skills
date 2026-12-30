# `gcloud compute health-checks create`

Create (non-legacy) health checks for load balanced instances. Back to [index](index.md).

### `grpc`  ⚠️ write

Create a gRPC health check to monitor load balanced instances.

```bash
gcloud compute health-checks create grpc NAME
```

- `--region`: Region of the gRPC health check to create. If not specified, you might be…

Flags: `--check-interval`, `--description`, `--enable-logging`, `--global`, `--grpc-service-name`, `--healthy-threshold`, `--port`, `--timeout`, `--unhealthy-threshold`, `--use-serving-port`

### `grpc-with-tls`  ⚠️ write

Create a gRPC with TLS health check to monitor load balanced instances.

```bash
gcloud compute health-checks create grpc-with-tls NAME
```

- `--region`: Region of the gRPC with TLS health check to create. If not specified, you…

Flags: `--check-interval`, `--description`, `--enable-logging`, `--global`, `--grpc-service-name`, `--healthy-threshold`, `--port`, `--timeout`, `--unhealthy-threshold`, `--use-serving-port`

### `http`  ⚠️ write

Create a HTTP health check to monitor load balanced instances.

```bash
gcloud compute health-checks create http NAME
```

- `--region`: Region of the HTTP health check to create. If not specified, you might be…

Flags: `--check-interval`, `--description`, `--enable-logging`, `--global`, `--healthy-threshold`, `--host`, `--port`, `--port-name`, `--proxy-header`, `--request-path`, `--response`, `--source-regions`, `--timeout`, `--unhealthy-threshold`, `--use-serving-port`

### `http2`  ⚠️ write

Create a HTTP2 health check to monitor load balanced instances.

```bash
gcloud compute health-checks create http2 NAME
gcloud compute health-checks create http2 my-health-check-name
```

- `--region`: Region of the HTTP2 health check to create. If not specified, you might be…

Flags: `--check-interval`, `--description`, `--enable-logging`, `--global`, `--healthy-threshold`, `--host`, `--port`, `--port-name`, `--proxy-header`, `--request-path`, `--response`, `--timeout`, `--unhealthy-threshold`, `--use-serving-port`

### `https`  ⚠️ write

Create a HTTPS health check to monitor load balanced instances.

```bash
gcloud compute health-checks create https NAME
```

- `--region`: Region of the HTTPS health check to create. If not specified, you might be…

Flags: `--check-interval`, `--description`, `--enable-logging`, `--global`, `--healthy-threshold`, `--host`, `--port`, `--port-name`, `--proxy-header`, `--request-path`, `--response`, `--source-regions`, `--timeout`, `--unhealthy-threshold`, `--use-serving-port`

### `ssl`  ⚠️ write

Create a SSL health check to monitor load balanced instances.

```bash
gcloud compute health-checks create ssl NAME
```

- `--region`: Region of the SSL health check to create. If not specified, you might be…

Flags: `--check-interval`, `--description`, `--enable-logging`, `--global`, `--healthy-threshold`, `--port`, `--port-name`, `--proxy-header`, `--request`, `--response`, `--timeout`, `--unhealthy-threshold`, `--use-serving-port`

### `tcp`  ⚠️ write

Create a TCP health check to monitor load balanced instances.

```bash
gcloud compute health-checks create tcp NAME
```

- `--region`: Region of the TCP health check to create. If not specified, you might be…

Flags: `--check-interval`, `--description`, `--enable-logging`, `--global`, `--healthy-threshold`, `--port`, `--port-name`, `--proxy-header`, `--request`, `--response`, `--source-regions`, `--timeout`, `--unhealthy-threshold`, `--use-serving-port`

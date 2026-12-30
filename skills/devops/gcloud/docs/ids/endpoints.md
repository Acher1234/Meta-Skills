# `gcloud ids endpoints`

Create and manage Cloud IDS Endpoints. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud IDS endpoint.

```bash
gcloud ids endpoints create ENDPOINT --network --severity
gcloud ids endpoints create my-endpoint --network=my-net --zone=us-central1-a --project=my-project --severity=LOW
gcloud ids endpoints create my-endpoint --network=my-net --zone=us-central1-a --project=my-project --severity=LOW --threat-exceptions=1000,2000
```

- `--network`: Name of the VPC network to monitor
- `--severity`: Minimum severity of threats to report on. _SEVERITY_ must be one of:…
- `--zone`: Zone of the endpoint. To set the `zone` attribute: * provide the argument…
- `--threat-exceptions`: List of threat IDs to be excepted from alerting. Passing empty list clears the…

Flags: `--async`, `--description`, `--enable-traffic-logs`, `--labels`, `--max-wait`

### `delete`  ⚠️ write

Delete a Cloud IDS endpoint.

```bash
gcloud ids endpoints delete ENDPOINT
gcloud ids endpoints delete my-ep --project=my-project --zone=us-central1-a
gcloud ids endpoints delete projects/myproject/locations/us-central1-a/endpoints/my-ep
```

- `--zone`: Zone of the endpoint. To set the `zone` attribute: * provide the argument…

Flags: `--async`, `--max-wait`

### `describe`

Describe a Cloud IDS endpoint.

```bash
gcloud ids endpoints describe ENDPOINT
gcloud ids endpoints describe my-ep --project=my-project --zone=us-central1-a
gcloud ids endpoints describe projects/myproject/locations/us-central1-a/endpoints/my-ep
```

- `--zone`: Zone of the endpoint. To set the `zone` attribute: * provide the argument…

### `list`

List Cloud IDS endpoints.

```bash
gcloud ids endpoints list
gcloud ids endpoints list --project=my-project
```

- `--project`: The Google Cloud project ID to use for this invocation. If omitted, then the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an existing Cloud IDS endpoint.

```bash
gcloud ids endpoints update ENDPOINT
gcloud ids endpoints update my-endpoint --threat-exceptions=1000,2000
gcloud ids endpoints update my-endpoint --threat-exceptions=
```

- `--zone`: Zone of the endpoint. To set the `zone` attribute: * provide the argument…
- `--threat-exceptions`: List of threat IDs to be excepted from alerting. Passing empty list clears the…

Flags: `--async`, `--max-wait`

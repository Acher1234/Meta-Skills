# `gcloud apigee deployments`

Manage deployments of Apigee API proxies in runtime environments. Back to [index](index.md).

### `describe`

Describe an Apigee API proxy deployment.

```bash
gcloud apigee deployments describe [REVISION]
gcloud apigee deployments describe --api=my-proxy --environment=prod
gcloud apigee deployments describe --api=my-proxy --environment=prod --format=json
```

- `--api`: Deployed API proxy. To set the `api` attribute: * provide the argument…
- `--environment`: Environment in which the proxy was deployed. To set the `environment`…

Flags: `--organization`

### `list`

List Apigee API proxy deployments.

```bash
gcloud apigee deployments list
gcloud apigee deployments list
gcloud apigee deployments list --organization=my-org
```

- `--organization`: The organization whose deployments should be listed.If unspecified, the Cloud…

Flags: `--api`, `--environment`, `--filter`, `--limit`, `--page-size`, `--revision`, `--sort-by`, `--uri`

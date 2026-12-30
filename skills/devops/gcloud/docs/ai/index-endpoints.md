# `gcloud ai index-endpoints`

Manage Vertex AI index endpoints. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Vertex AI index endpoint.

```bash
gcloud ai index-endpoints create --display-name
```

- `--display-name`: Display name of the index endpoint.
- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--description`, `--enable-private-service-connect`, `--encryption-kms-key-name`, `--labels`, `--network`, `--project-allowlist`, `--public-endpoint-enabled`

### `delete`  ⚠️ write

Delete an existing Vertex AI index endpoint.

```bash
gcloud ai index-endpoints delete INDEX_ENDPOINT
```

- `--region`: Cloud region for the index_endpoint. To set the `region` attribute: * provide…

### `deploy-index`  ⚠️ write

Deploy an index to a Vertex AI index endpoint.

```bash
gcloud ai index-endpoints deploy-index INDEX_ENDPOINT --deployed-index-id --display-name --index
gcloud ai index-endpoints deploy-index 456 --project=example --region=us-central1 --index=345 --deployed-index-id=deployed-index-345 --display-name=deployed-index-345 --min-replica-count=2 --max-replica-count=10 --reserved-ip-ranges=vertex-ai-ip-range-1,vertex-ai-ip-range-2
```

- `--index`: ID of the index.
- `--deployed-index-id`: Id of the deployed index.
- `--display-name`: Display name of the deployed index.
- `--region`: Cloud region for the index_endpoint. To set the `region` attribute: * provide…
- `--min-replica-count`: Minimum number of machine replicas the deployed index will be always deployed…

Flags: `--allowed-issuers`, `--audiences`, `--deployment-group`, `--deployment-tier`, `--enable-access-logging`, `--machine-type`, `--max-replica-count`, `--psc-automation-configs`, `--reserved-ip-ranges`

### `describe`

Gets detailed index endpoint information about the given index endpoint id.

```bash
gcloud ai index-endpoints describe INDEX_ENDPOINT
```

- `--region`: Cloud region for the index_endpoint. To set the `region` attribute: * provide…

### `list`

Lists the index endpoints of the given project and region.

```bash
gcloud ai index-endpoints list
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `mutate-deployed-index`  ⚠️ write

Mutate an existing deployed index from a Vertex AI index endpoint.

```bash
gcloud ai index-endpoints mutate-deployed-index INDEX_ENDPOINT --deployed-index-id
gcloud ai index-endpoints mutate-deployed-index 456 --project=example --region=us-central1 --deployed-index-id=deployed-index-123 --min-replica-count=2 --max-replica-count=10 --reserved-ip-ranges=vertex-ai-ip-ranges-1,vertex-ai-ip-ranges-2 --enable-access-logging --audiences=aud1,aud2 --allowed-issuers=issuer1,issuer2 --deployment-group=test
```

- `--deployed-index-id`: Id of the deployed index.
- `--region`: Cloud region for the index_endpoint. To set the `region` attribute: * provide…
- `--min-replica-count`: Minimum number of machine replicas the deployed index will be always deployed…
- `--max-replica-count`: Maximum number of machine replicas the deployed index will be always deployed…
- `--reserved-ip-ranges`: List of reserved IP ranges deployed index will be deployed to.

Flags: `--allowed-issuers`, `--audiences`, `--deployment-group`, `--enable-access-logging`, `--machine-type`

### `undeploy-index`  ⚠️ write

Undeploy an index from a Vertex AI index endpoint.

```bash
gcloud ai index-endpoints undeploy-index INDEX_ENDPOINT --deployed-index-id
```

- `--deployed-index-id`: Id of the deployed index.
- `--region`: Cloud region for the index_endpoint. To set the `region` attribute: * provide…

### `update`  ⚠️ write

Update an Vertex AI index endpoint.

```bash
gcloud ai index-endpoints update INDEX_ENDPOINT
```

- `--region`: Cloud region for the index_endpoint. To set the `region` attribute: * provide…

Flags: `--description`, `--display-name` (+3 more: `--help`)

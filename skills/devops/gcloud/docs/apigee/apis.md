# `gcloud apigee apis`

Manage Apigee API proxies. Back to [index](index.md).

### `delete`  ⚠️ write

Delete an Apigee API proxy.

```bash
gcloud apigee apis delete API
gcloud apigee apis delete my-proxy
gcloud apigee apis delete my-proxy --organization=my-org
```

- `--organization`: Apigee organization containing the API proxy. If unspecified, the Cloud…

### `deploy`

Deploy an Apigee API proxy to an environment.

```bash
gcloud apigee apis deploy [REVISION]
gcloud apigee apis deploy --environment=test --api=demo
gcloud apigee apis deploy 3 --organization=my-org --environment=test --api=demo --override
```

- `--environment`: Environment in which to deploy the API proxy. To get a list of available…
- `--api`: API proxy to be deployed. To get a list of available API proxies, run…
- `--organization`: Apigee organization of the proxy and environment. If unspecified, the Cloud…
- `--override`: Force the deployment of the new revision, overriding any currently deployed…

Flags: `--service-account`

### `describe`

Describe an Apigee API proxy.

```bash
gcloud apigee apis describe API
gcloud apigee apis describe proxy-name
gcloud apigee apis describe other-proxy-name --organization=org-name
```

- `--organization`: Apigee organization containing the API proxy. If unspecified, the Cloud…

Flags: `--verbose`

### `import`

Import an Apigee API proxy from local files.

```bash
gcloud apigee apis import API (--from-bundle \| --from-template)
gcloud apigee apis import helloworld --from-bundle=./helloworld.zip
gcloud apigee apis import helloworld --from-template=./helloworld.yaml
```

- `--from-bundle`: Path to an Apigee API proxy bundle ZIP file to import the API proxy from. The…
- `--from-template`: Path to an Apigee Feature Template YAML file to import the API proxy from. The…

Flags: `--organization`

### `list`

List Apigee API proxies.

```bash
gcloud apigee apis list
gcloud apigee apis list
gcloud apigee apis list --organization=my-org
```

- `--organization`: ID of the organization or fully qualified identifier for the organization. To…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `undeploy`  ⚠️ write

Undeploy an Apigee API proxy from an environment.

```bash
gcloud apigee apis undeploy [REVISION]
gcloud apigee apis undeploy --environment=test --api=my-api
gcloud apigee apis undeploy 3 --organization=test-org --environment=test --api=my-api
```

- `--environment`: Environment from which to undeploy the API proxy. To get a list of available…
- `--api`: API proxy to be undeployed. Must currently be deployed. To get a list of…
- `--organization`: Apigee organization of the proxy and environment. To set the `organization`…

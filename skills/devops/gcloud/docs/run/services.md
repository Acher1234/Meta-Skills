# `gcloud run services`

View and manage your Cloud Run services. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Cloud Run service.

```bash
gcloud run services add-iam-policy-binding SERVICE --member --role
gcloud run services add-iam-policy-binding my-service --region='us-central1' --member='user:test-user@gmail.com' --role='roles/run.invoker'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--condition`, `--condition-from-file`, `--endpoint-mode`

### `delete`  ⚠️ write

Delete a service.

```bash
gcloud run services delete SERVICE
gcloud run services delete <service-name>
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--async`, `--endpoint-mode`, `--namespace`

### `describe`

Obtain details about a given service.

```bash
gcloud run services describe SERVICE
gcloud run services describe <service-name>
gcloud run services describe <service-name> --format=yaml
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`, `--namespace`

### `get-iam-policy`

Get the IAM policy for a Cloud Run service.

```bash
gcloud run services get-iam-policy SERVICE
gcloud run services get-iam-policy --region=us-central1 my-service
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List available services.

```bash
gcloud run services list
gcloud run services list
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `proxy`  ⚠️ write

Proxy a service to localhost authenticating as the active account or with the specified token.

```bash
gcloud run services proxy SERVICE
gcloud run services proxy my-service --port=8080
gcloud run services proxy my-service --tag=my-tag
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…
- `--port`: Local port number to expose the proxied service. If not specified, it will be…
- `--tag`: Traffic tag of the service to expose via the proxy. If not specified, the…

Flags: `--endpoint-mode`, `--namespace`, `--token`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding of a Cloud Run service.

```bash
gcloud run services remove-iam-policy-binding SERVICE --member --role
gcloud run services remove-iam-policy-binding my-service --region='us-central1' --member='user:test-user@gmail.com' --role='roles/run.invoker'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--all`, `--condition`, `--condition-from-file`, `--endpoint-mode`

### `replace`  ⚠️ write

Create or replace a service from a YAML service specification.

```bash
gcloud run services replace [FILE]
gcloud run services replace myservice.yaml
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--async`, `--dry-run`, `--endpoint-mode`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a service.

```bash
gcloud run services set-iam-policy SERVICE POLICY_FILE
gcloud run services set-iam-policy --region=us-central1 my-service policy.json
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`

### `update`  ⚠️ write

Update Cloud Run environment variables and other configuration settings.

```bash
gcloud run services update [SERVICE]
gcloud run services update myservice --update-env-vars=KEY1=VALUE1,KEY2=VALUE2
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…
- `--update-env-vars`: List of key-value pairs to set as environment variables.

Flags: `--args`, `--async`, `--binary-authorization`, `--breakglass`, `--command`, `--concurrency`, `--container`, `--cpu`, `--cpu-boost`, `--cpu-throttling`, `--default-url`, `--depends-on`, `--deploy-health-check`, `--encryption-key-shutdown-hours`, `--endpoint-mode`, `--env-vars-file`, `--execution-environment`, `--gpu`, `--gpu-type`, `--gpu-zonal-redundancy` (+65 more: `--help`)

### `update-traffic`  ⚠️ write

Adjust the traffic assignments for a Cloud Run service.

```bash
gcloud run services update-traffic [SERVICE]
gcloud run services update-traffic myservice --to-revisions=myservice-s5sxn=10,myservice-cp9kw=90
gcloud run services update-traffic myservice --to-revisions=myservice-s5sxn=20
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…
- `--to-revisions`: Comma separated list of traffic assignments in the form…

Flags: `--async`, `--endpoint-mode`, `--namespace`, `--set-tags`, `--to-latest`, `--to-tags` (+3 more: `--help`)

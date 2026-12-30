# `gcloud run worker-pools`

View and manage your Cloud Run worker pools. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Cloud Run worker pool.

```bash
gcloud run worker-pools add-iam-policy-binding WORKERPOOL --member --role
gcloud run worker-pools add-iam-policy-binding my-worker-pool --region='us-central1' --member='user:test-user@gmail.com' --role='roles/run.developer'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: The Cloud Run region. To set the `region` attribute: * provide the argument…

Flags: `--condition`, `--condition-from-file`, `--endpoint-mode`

### `delete`  ⚠️ write

Delete a worker-pool.

```bash
gcloud run worker-pools delete WORKER_POOL
gcloud run worker-pools delete <worker-pool-name>
```

- `--region`: The Cloud region for the WorkerPool. Overrides the default `run/region`…

Flags: `--async`, `--endpoint-mode`

### `deploy`  ⚠️ write

Create or update a Cloud Run worker-pool.

```bash
gcloud run worker-pools deploy [WORKER_POOL]
gcloud run worker-pools deploy my-backend --image=us-docker.pkg.dev/project/image
gcloud run worker-pools deploy --image=us-docker.pkg.dev/project/image
```

- `--region`: The Cloud region for the WorkerPool. Overrides the default `run/region`…
- `--image`: Name of the container image to deploy (e.g.…

Flags: `--args`, `--async`, `--binary-authorization`, `--breakglass`, `--command`, `--container`, `--cpu`, `--depends-on`, `--description`, `--encryption-key-shutdown-hours`, `--endpoint-mode`, `--env-vars-file`, `--gpu`, `--gpu-type`, `--gpu-zonal-redundancy`, `--instances`, `--key`, `--labels`, `--memory`, `--network` (+39 more: `--help`)

### `describe`

Obtain details about a given worker-pool.

```bash
gcloud run worker-pools describe WORKER_POOL
gcloud run worker-pools describe <worker-pool-name>
gcloud run worker-pools describe <worker-pool-name> --format=yaml
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`

### `get-iam-policy`

Get the IAM policy for a Cloud Run worker pool.

```bash
gcloud run worker-pools get-iam-policy WORKERPOOL
gcloud run worker-pools get-iam-policy --region=us-central1 my-worker-pool
```

- `--region`: The Cloud Run region. To set the `region` attribute: * provide the argument…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List available worker-pools.

```bash
gcloud run worker-pools list
gcloud run worker-pools list
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding of a Cloud Run worker pool.

```bash
gcloud run worker-pools remove-iam-policy-binding WORKERPOOL --member --role
gcloud run worker-pools remove-iam-policy-binding my-worker-pool --region='us-central1' --member='user:test-user@gmail.com' --role='roles/run.developer'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: The Cloud Run region. To set the `region` attribute: * provide the argument…

Flags: `--all`, `--condition`, `--condition-from-file`, `--endpoint-mode`

### `replace`  ⚠️ write

Create or replace a worker-pool from a YAML worker-pool specification.

```bash
gcloud run worker-pools replace [FILE]
gcloud run worker-pools replace my-worker-pool.yaml
```

Flags: `--async`, `--dry-run`, `--endpoint-mode`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a worker pool.

```bash
gcloud run worker-pools set-iam-policy WORKERPOOL POLICY_FILE
gcloud run worker-pools set-iam-policy --region=us-central1 my-worker-pool policy.json
```

- `--region`: The Cloud Run region. To set the `region` attribute: * provide the argument…

Flags: `--endpoint-mode`

### `update`  ⚠️ write

Update Cloud Run environment variables and other configuration settings.

```bash
gcloud run worker-pools update [WORKER_POOL]
gcloud run worker-pools update myworkerpool --update-env-vars=KEY1=VALUE1,KEY2=VALUE2
```

- `--region`: The Cloud region for the WorkerPool. Overrides the default `run/region`…
- `--update-env-vars`: List of key-value pairs to set as environment variables.

Flags: `--args`, `--async`, `--binary-authorization`, `--breakglass`, `--command`, `--container`, `--cpu`, `--depends-on`, `--description`, `--encryption-key-shutdown-hours`, `--endpoint-mode`, `--env-vars-file`, `--gpu`, `--gpu-type`, `--gpu-zonal-redundancy`, `--image`, `--instances`, `--key`, `--labels`, `--memory` (+38 more: `--help`)

### `update-instance-split`  ⚠️ write

Adjust the instance assignments for a Cloud Run worker-pool.

```bash
gcloud run worker-pools update-instance-split [WORKER_POOL]
gcloud run worker-pools update-instance-split my-worker-pool --to-revisions=my-worker-pool-s5sxn=10,my-worker-pool-cp9kw=90
gcloud run worker-pools update-instance-split my-worker-pool --to-revisions=my-worker-pool-s5sxn=20
```

- `--region`: The Cloud region for the WorkerPool. Overrides the default `run/region`…
- `--to-revisions`: Comma separated list of instance assignments in the form…

Flags: `--async`, `--breakglass`, `--endpoint-mode`, `--to-latest`

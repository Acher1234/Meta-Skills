# `gcloud run jobs`

View and manage your Cloud Run jobs. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Cloud Run job.

```bash
gcloud run jobs add-iam-policy-binding JOB --member --role
gcloud run jobs add-iam-policy-binding my-job --region='us-central1' --member='user:test-user@gmail.com' --role='roles/run.invoker'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`

### `create`  ⚠️ write

Create a Cloud Run job.

```bash
gcloud run jobs create [JOB]
gcloud run jobs create my-data-transformation --image=us-docker.pkg.dev/project/image
gcloud run jobs create --image=us-docker.pkg.dev/project/image
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…
- `--image`: Name of the container image to deploy (e.g.…

Flags: `--args`, `--async`, `--binary-authorization`, `--breakglass`, `--command`, `--container`, `--cpu`, `--depends-on`, `--endpoint-mode`, `--env-vars-file`, `--execute-now`, `--gpu`, `--gpu-type`, `--gpu-zonal-redundancy`, `--key`, `--labels`, `--max-retries`, `--memory`, `--network`, `--network-tags` (+25 more: `--help`)

### `delete`  ⚠️ write

Delete a job.

```bash
gcloud run jobs delete JOB
gcloud run jobs delete job-name
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--async`, `--endpoint-mode`

### `deploy`  ⚠️ write

Create or update a Cloud Run job.

```bash
gcloud run jobs deploy [JOB]
gcloud run jobs deploy my-data-transformation --image=us-docker.pkg.dev/project/image
gcloud run jobs deploy --image=us-docker.pkg.dev/project/image
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…
- `--image`: Name of the container image to deploy (e.g.…

Flags: `--args`, `--async`, `--binary-authorization`, `--breakglass`, `--command`, `--container`, `--cpu`, `--depends-on`, `--endpoint-mode`, `--env-vars-file`, `--execute-now`, `--gpu`, `--gpu-type`, `--gpu-zonal-redundancy`, `--key`, `--labels`, `--max-retries`, `--memory`, `--network`, `--network-tags` (+29 more: `--help`)

### `describe`

Obtain details about jobs.

```bash
gcloud run jobs describe JOB
gcloud run jobs describe my-job
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`

### `execute`  ⚠️ write

Execute a job.

```bash
gcloud run jobs execute [JOB]
gcloud run jobs execute my-job
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--args`, `--async`, `--container`, `--endpoint-mode`, `--task-timeout`, `--tasks`, `--wait` (+1 more: `--help`)

### `get-iam-policy`

Get the IAM policy for a Cloud Run job.

```bash
gcloud run jobs get-iam-policy JOB
gcloud run jobs get-iam-policy --region=us-central1 my-job
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List jobs.

```bash
gcloud run jobs list
gcloud run jobs list
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding of a Cloud Run job.

```bash
gcloud run jobs remove-iam-policy-binding JOB --member --role
gcloud run jobs remove-iam-policy-binding my-job --region='us-central1' --member='user:test-user@gmail.com' --role='roles/run.invoker'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`

### `replace`  ⚠️ write

Create or replace a job from a YAML job specification.

```bash
gcloud run jobs replace [FILE]
gcloud run jobs replace myjob.yaml
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--async`, `--endpoint-mode`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a job.

```bash
gcloud run jobs set-iam-policy JOB POLICY_FILE
gcloud run jobs set-iam-policy --region=us-central1 my-job policy.json
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`

### `update`  ⚠️ write

Update a Cloud Run Job.

```bash
gcloud run jobs update [JOB]
gcloud run jobs update my-job --image=us-docker.pkg.dev/project/image
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…
- `--image`: Name of the container image to deploy (e.g.…

Flags: `--args`, `--async`, `--binary-authorization`, `--breakglass`, `--command`, `--container`, `--cpu`, `--depends-on`, `--endpoint-mode`, `--env-vars-file`, `--execute-now`, `--gpu`, `--gpu-type`, `--gpu-zonal-redundancy`, `--key`, `--labels`, `--max-retries`, `--memory`, `--network`, `--network-tags` (+36 more: `--help`)

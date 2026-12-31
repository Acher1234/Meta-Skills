# `gcloud functions`

Manage Google Cloud Functions. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Adds an IAM policy binding for a Google Cloud Function.

```bash
gcloud functions add-iam-policy-binding NAME --member --role
gcloud functions add-iam-policy-binding FUNCTION-1 --member=MEMBER-1 --role=ROLE-1
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: The Cloud region for the function. Overrides the default `functions/region`…

### `add-invoker-policy-binding`  ⚠️ write

Adds an invoker binding to the IAM policy of a Google Cloud Function.

```bash
gcloud functions add-invoker-policy-binding NAME --member
gcloud functions add-invoker-policy-binding FUNCTION-1 --member=MEMBER-1
```

- `--member`: The principal to add to the IAM policy. Should be of the form…
- `--region`: The Cloud region for the function. Overrides the default `functions/region`…

### `call`  ⚠️ write

Triggers execution of a Google Cloud Function.

```bash
gcloud functions call NAME
gcloud functions call helloWorld --data='{"message": "Hello World!"}'
```

- `--region`: The Cloud region for the function. Overrides the default `functions/region`…
- `--data`: JSON string with data that will be passed to the function.

Flags: `--cloud-event`

### `delete`  ⚠️ write

Delete a Google Cloud Function.

```bash
gcloud functions delete NAME
```

- `--region`: The Cloud region for the function. Overrides the default `functions/region`…

### `deploy`  ⚠️ write

Create or update a Google Cloud Function.

```bash
gcloud functions deploy NAME
gcloud functions deploy my_function --runtime=python37 --trigger-event=providers/cloud.firestore/eventTypes/document.write --trigger-resource=projects/project_id/databases/(default)/documents/messages/{pushId}
```

- `--region`: The Cloud region for the function. Overrides the default `functions/region`…
- `--runtime`: Runtime in which to run the function. Required when deploying a new function;…
- `--trigger-event`: Specifies which action should trigger the function. For a list of acceptable…
- `--trigger-resource`: Specifies which resource from `--trigger-event` is being observed. E.g. if…

Flags: `--allow-unauthenticated`, `--binary-authorization`, `--build-env-vars-file`, `--build-service-account`, `--build-worker-pool`, `--concurrency`, `--cpu`, `--direct-vpc-egress`, `--docker-registry`, `--docker-repository`, `--egress-settings`, `--entry-point`, `--env-vars-file`, `--gen2`, `--ignore-file`, `--ingress-settings`, `--kms-key`, `--max-instances`, `--memory`, `--min-instances` (+45 more: `--help`)

### `describe`

Display details of a Google Cloud Function.

```bash
gcloud functions describe NAME
```

- `--region`: The Cloud region for the function. Overrides the default `functions/region`…

Flags: `--v2`

### `detach`  ⚠️ write

Detach a Cloud Functions v2 function from its existing environment and make it a native Cloud Run function.

```bash
gcloud functions detach NAME
```

- `--region`: The Cloud region for the function. Overrides the default `functions/region`…

### `get-iam-policy`

Get IAM policy for a Google Cloud Function.

```bash
gcloud functions get-iam-policy NAME
gcloud functions get-iam-policy FUNCTION-1
```

- `--region`: The Cloud region for the function. Overrides the default `functions/region`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list`

List Google Cloud Functions.

```bash
gcloud functions list
```

Flags: `--filter`, `--limit`, `--page-size`, `--regions`, `--sort-by`, `--v2`

### `remove-iam-policy-binding`  ⚠️ write

Removes an IAM policy binding from a Google Cloud Function.

```bash
gcloud functions remove-iam-policy-binding NAME --member --role
gcloud functions remove-iam-policy-binding FUNCTION-1 --member=MEMBER-1 --role=ROLE-1
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: The Cloud region for the function. Overrides the default `functions/region`…

### `remove-invoker-policy-binding`  ⚠️ write

Removes an invoker binding from the IAM policy of a Google Cloud Function.

```bash
gcloud functions remove-invoker-policy-binding NAME --member
gcloud functions remove-invoker-policy-binding FUNCTION-1 --member=MEMBER-1
```

- `--member`: The principal to remove from the IAM policy. Should be of the form…
- `--region`: The Cloud region for the function. Overrides the default `functions/region`…

### `set-iam-policy`  ⚠️ write

Sets IAM policy for a Google Cloud Function.

```bash
gcloud functions set-iam-policy NAME POLICY_FILE
gcloud functions set-iam-policy FUNCTION-1 POLICY-FILE-1
```

- `--region`: The Cloud region for the function. Overrides the default `functions/region`…

### `upgrade`  ⚠️ write

Upgrade a 1st gen Cloud Function to the Cloud Run function.

```bash
gcloud functions upgrade NAME
gcloud functions upgrade foo --setup-config
gcloud functions upgrade foo --redirect-traffic
```

- `--region`: The Cloud region for the function. Overrides the default `functions/region`…
- `--setup-config`: Sets up the function upgrade config by creating a 2nd gen copy of the…
- `--redirect-traffic`: Redirects production traffic to the 2nd gen copy of the function.

Flags: `--abort`, `--commit`, `--max-instances`, `--rollback-traffic`, `--runtime`, `--skip-detach`, `--trigger-service-account`

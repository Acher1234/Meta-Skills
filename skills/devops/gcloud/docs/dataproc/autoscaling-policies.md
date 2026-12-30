# `gcloud dataproc autoscaling-policies`

Create and manage Dataproc autoscaling policies. Back to [index](index.md).

### `delete`  ⚠️ write

Delete an autoscaling policy.

```bash
gcloud dataproc autoscaling-policies delete AUTOSCALING_POLICY
```

- `--region`: Dataproc region for the autoscaling policy. Each Dataproc region constitutes…

### `describe`

Describe an autoscaling policy.

```bash
gcloud dataproc autoscaling-policies describe AUTOSCALING_POLICY
```

- `--region`: Dataproc region for the autoscaling policy. Each Dataproc region constitutes…

### `export`

Export an autoscaling policy.

```bash
gcloud dataproc autoscaling-policies export AUTOSCALING_POLICY
```

- `--region`: Dataproc region for the autoscaling policy. Each Dataproc region constitutes…

Flags: `--destination`

### `get-iam-policy`

Get IAM policy for an autoscaling policy.

```bash
gcloud dataproc autoscaling-policies get-iam-policy AUTOSCALING_POLICY
```

- `--region`: Dataproc region for the autoscaling policy. Each Dataproc region constitutes…

### `import`  ⚠️ write

Import an autoscaling policy.

```bash
gcloud dataproc autoscaling-policies import AUTOSCALING_POLICY
```

- `--region`: Dataproc region for the autoscaling policy. Each Dataproc region constitutes…

Flags: `--source`

### `list`

List autoscaling policies.

```bash
gcloud dataproc autoscaling-policies list
```

- `--region`: Dataproc region to use. Each Dataproc region constitutes an independent…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `set-iam-policy`  ⚠️ write

Set IAM policy for an autoscaling policy.

```bash
gcloud dataproc autoscaling-policies set-iam-policy AUTOSCALING_POLICY POLICY_FILE
```

- `--region`: Dataproc region for the autoscaling policy. Each Dataproc region constitutes…

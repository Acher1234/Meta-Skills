# `gcloud bigtable instances`

Manage Cloud Bigtable instances. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Cloud Bigtable instance.

```bash
gcloud bigtable instances add-iam-policy-binding INSTANCE --member --role
gcloud bigtable instances add-iam-policy-binding my-instance --member=`user:test-user@gmail.com` --role=`roles/editor`
gcloud bigtable instances add-iam-policy-binding my-instance --member=`user:test-user@gmail.com` --role=`roles/bigtable.admin` --condition=`expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31`
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `create`  ⚠️ write

Create a new Bigtable instance.

```bash
gcloud bigtable instances create INSTANCE --display-name
gcloud bigtable instances create my-instance-id --display-name="My Instance" --cluster-config=id=my-cluster-id,zone=us-east1-c
gcloud bigtable instances create my-instance-id --display-name="My Instance" --cluster-config=id=my-cluster-id-1,zone=us-east1-c --cluster-config=id=my-cluster-id-2,zone=us-west1-c,nodes=3
```

- `--display-name`: Friendly name of the instance.
- `--cluster-config`: *Repeatable*. Specify cluster config as a key-value dictionary. This is the…

Flags: `--async`, `--cluster`, `--cluster-num-nodes`, `--cluster-storage-type`, `--cluster-zone`, `--edition`, `--instance-type`, `--tags`

### `delete`  ⚠️ write

Delete an existing Bigtable instance.

```bash
gcloud bigtable instances delete INSTANCE …
gcloud bigtable instances delete my-instance-id
```

### `describe`

Describe an existing Bigtable instance.

```bash
gcloud bigtable instances describe INSTANCE
gcloud bigtable instances describe my-instance-id
```

### `get-iam-policy`

Get the IAM policy for a Cloud Bigtable instance.

```bash
gcloud bigtable instances get-iam-policy INSTANCE
gcloud bigtable instances get-iam-policy my-instance-id
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List existing Bigtable instances.

```bash
gcloud bigtable instances list
gcloud bigtable instances list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a Cloud Bigtable instance.

```bash
gcloud bigtable instances remove-iam-policy-binding INSTANCE --member --role
gcloud bigtable instances remove-iam-policy-binding my-instance --member=`user:test-user@gmail.com` --role=`roles/editor`
gcloud bigtable instances remove-iam-policy-binding my-instance --member=`user:test-user@gmail.com` --role=`roles/bigtable.admin` --condition=`expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31`
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set IAM policy for an instance.

```bash
gcloud bigtable instances set-iam-policy INSTANCE POLICY_FILE
gcloud bigtable instances set-iam-policy my-instance-id policy.json
```

### `update`  ⚠️ write

Modify an existing Bigtable instance.

```bash
gcloud bigtable instances update INSTANCE
gcloud bigtable instances update my-instance-id --display-name="Updated Instance Name"
gcloud bigtable instances update my-instance-id --edition=ENTERPRISE_PLUS
```

- `--display-name`: Friendly name of the instance.
- `--edition`: The edition of the instance. _EDITION_ must be one of: *ENTERPRISE*,…

### `upgrade`  ⚠️ write

Upgrade an existing instance's type from development to production.

```bash
gcloud bigtable instances upgrade INSTANCE
gcloud bigtable instances upgrade my-instance-id
```

Flags: `--async`

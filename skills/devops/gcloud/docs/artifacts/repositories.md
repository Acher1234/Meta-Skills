# `gcloud artifacts repositories`

Manage Artifact Registry repositories. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to the IAM policy of an Artifact Registry repository.

```bash
gcloud artifacts repositories add-iam-policy-binding REPOSITORY --member --role
gcloud artifacts repositories add-iam-policy-binding my-repo --member='user:test-user@gmail.com' --role='roles/editor' --location='us-central1'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: Location of the repository. Overrides the default artifacts/location property…

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Create an Artifact Registry repository.

```bash
gcloud artifacts repositories create REPOSITORY --repository-format
gcloud artifacts repositories create my-repo --repository-format=docker
gcloud artifacts repositories create my-repo --repository-format=docker --kms-key=projects/my-project/locations/us/keyRings/my-kr/cryptoKeys/my-key
```

- `--repository-format`: Format of the repository. REPOSITORY_FORMAT must be one of: apt APT package…
- `--location`: Location of the repository. Overrides the default artifacts/location property…
- `--kms-key`: Name of the encryption key that's used for encrypting the contents of the…

Flags: `--allow-snapshot-overwrites`, `--allow-vulnerability-scanning`, `--async`, `--description`, `--disable-platform-logs`, `--disable-remote-validation`, `--disable-vulnerability-scanning`, `--enable-platform-logs`, `--immutable-tags`, `--labels`, `--mode`, `--remote-apt-repo`, `--remote-apt-repo-path`, `--remote-docker-repo`, `--remote-go-repo`, `--remote-mvn-repo`, `--remote-npm-repo`, `--remote-password-secret-version`, `--remote-python-repo`, `--remote-repo-config-desc` (+7 more: `--help`)

### `delete`  ⚠️ write

Delete an Artifact Registry repository.

```bash
gcloud artifacts repositories delete REPOSITORY
gcloud artifacts repositories delete my-repo
```

- `--location`: Location of the repository. Overrides the default artifacts/location property…

Flags: `--async`

### `delete-cleanup-policies`  ⚠️ write

Delete cleanup policies from an Artifact Registry repository.

```bash
gcloud artifacts repositories delete-cleanup-policies REPOSITORY --policynames
gcloud artifacts repositories delete-cleanup-policies my-repo --policynames=policy_a
```

- `--policynames`: Comma-separated list of cleanup policy names to delete.
- `--location`: Location of the repository. Overrides the default artifacts/location property…

### `describe`

Describe an Artifact Registry repository.

```bash
gcloud artifacts repositories describe REPOSITORY
gcloud artifacts repositories describe my-repo --location=us-west1
```

- `--location`: Location of the repository. Overrides the default artifacts/location property…

### `get-iam-policy`

Get IAM policy for an Artifact Registry repository.

```bash
gcloud artifacts repositories get-iam-policy REPOSITORY
gcloud artifacts repositories get-iam-policy my-repo
```

- `--location`: Location of the repository. Overrides the default artifacts/location property…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List repositories in the specified project.

```bash
gcloud artifacts repositories list
gcloud artifacts repositories list --limit=5
gcloud artifacts repositories list --filter='name="projects/my-project/locations/us/repositories/my_repo"'
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--page-size`, `--sort-by`

### `list-cleanup-policies`

List cleanup policies of an Artifact Registry repository.

```bash
gcloud artifacts repositories list-cleanup-policies REPOSITORY
gcloud artifacts repositories list-cleanup-policies my-repo
```

- `--location`: Location of the repository. Overrides the default artifacts/location property…

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from the IAM policy of an Artifact Registry repository.

```bash
gcloud artifacts repositories remove-iam-policy-binding REPOSITORY --member --role
gcloud artifacts repositories remove-iam-policy-binding my-repo --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: Location of the repository. Overrides the default artifacts/location property…

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-cleanup-policies`  ⚠️ write

Set or update cleanup policies for an Artifact Registry repository.

```bash
gcloud artifacts repositories set-cleanup-policies REPOSITORY
gcloud artifacts repositories set-cleanup-policies my-repo --policy=policy.json
```

- `--location`: Location of the repository. Overrides the default artifacts/location property…
- `--policy`: Path to a local JSON formatted file containing valid cleanup policies.

Flags: `--dry-run`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for an Artifact Registry repository.

```bash
gcloud artifacts repositories set-iam-policy REPOSITORY POLICY_FILE
gcloud artifacts repositories set-iam-policy my-repo policy.json
```

- `--location`: Location of the repository. Overrides the default artifacts/location property…

### `update`  ⚠️ write

Update an Artifact Registry repository.

```bash
gcloud artifacts repositories update REPOSITORY
gcloud artifacts repositories update my-repo --description="New description"
```

- `--location`: Location of the repository. Overrides the default artifacts/location property…
- `--description`: Description for the repository.

Flags: `--allow-vulnerability-scanning`, `--disable-platform-logs`, `--disable-remote-validation`, `--disable-vulnerability-scanning`, `--enable-platform-logs`, `--immutable-tags`, `--remote-password-secret-version`, `--remote-username`, `--severity`, `--upstream-policy-file` (+4 more: `--help`)

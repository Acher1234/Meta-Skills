# `gcloud gemini code-repository-indexes repository-groups`

Manage Repository Group resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a repository group for a given code repository index instance.

```bash
gcloud gemini code-repository-indexes repository-groups create REPOSITORY_GROUP
gcloud gemini code-repository-indexes repository-groups create my-repository-group --code-repository-index=my-instance --project=my-project
gcloud gemini code-repository-indexes repository-groups create projects/my-project/locations/us-central1/codeRepositoryIndexes/my-instance/repositoryGroups/my-repository-group
```

- `--location`: The location id of the repositoryGroup resource. To set the `location`…
- `--code-repository-index`: The codeRepositoryIndex id of the repositoryGroup resource. To set the…

Flags: `--async`, `--labels`, `--repositories`, `--request-id`, `--resources`

### `delete`  ⚠️ write

Delete a repository group from a given code repository index instance.

```bash
gcloud gemini code-repository-indexes repository-groups delete REPOSITORY_GROUP
gcloud gemini code-repository-indexes repository-groups delete my-repository-group --code-repository-index=my-instance --project=my-project
```

- `--location`: The location id of the repositoryGroup resource. To set the `location`…
- `--code-repository-index`: The codeRepositoryIndex id of the repositoryGroup resource. To set the…

Flags: `--async`, `--request-id`

### `describe`

Get details of a code repository index instance.

```bash
gcloud gemini code-repository-indexes repository-groups describe REPOSITORY_GROUP
gcloud gemini code-repository-indexes repository-groups describe my-repository-group --code-repository-index=my-instance --project=my-project
```

- `--location`: The location id of the repositoryGroup resource. To set the `location`…
- `--code-repository-index`: The codeRepositoryIndex id of the repositoryGroup resource. To set the…

### `get-iam-policy`

Get the IAM policy for a code repository index repository group.

```bash
gcloud gemini code-repository-indexes repository-groups get-iam-policy REPOSITORY_GROUP
gcloud gemini code-repository-indexes repository-groups get-iam-policy my-repository-group --region=us-central1 --code-repository-index=my-index
```

- `--location`: Location of the Gemini resource. To set the `location` attribute: * provide…
- `--code-repository-index`: ID of the code repository index resource. To set the `code-repository-index`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List all repository group for a given code repository index instance.

```bash
gcloud gemini code-repository-indexes repository-groups list --code-repository-index
gcloud gemini code-repository-indexes repository-groups list --code-repository-index=my-instance --project=my-project
```

- `--code-repository-index`: ID of the codeRepositoryIndex or fully qualified identifier for the…
- `--location`: The location id of the codeRepositoryIndex resource. To set the `location`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `set-iam-policy`  ⚠️ write

Get the IAM policy for a code repository index repository group.

```bash
gcloud gemini code-repository-indexes repository-groups set-iam-policy REPOSITORY_GROUP POLICY_FILE
gcloud gemini code-repository-indexes repository-groups set-iam-policy my-repository-group policy.json --region=us-central1 --code-repository-index=my-index
```

- `--location`: Location of the Gemini resource. To set the `location` attribute: * provide…
- `--code-repository-index`: ID of the code repository index resource. To set the `code-repository-index`…

### `update`  ⚠️ write

Update the configuration of a repository group.

```bash
gcloud gemini code-repository-indexes repository-groups update REPOSITORY_GROUP
gcloud gemini code-repository-indexes repository-groups update my-repository-group --code-repository-index=my-instance --project=my-project
```

- `--location`: The location id of the repositoryGroup resource. To set the `location`…
- `--code-repository-index`: The codeRepositoryIndex id of the repositoryGroup resource. To set the…

Flags: `--async`, `--labels`, `--repositories`, `--request-id`, `--resources` (+9 more: `--help`)

# `gcloud builds repositories`

Manage repositories for Cloud Build. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud Build repository.

```bash
gcloud builds repositories create REPOSITORY --remote-uri
gcloud builds repositories create my-repo --remote-uri=https://github.com/octocat/Hello-World.git --connection=my-conn --region=us-central1
```

- `--remote-uri`: The remote git clone URL of the repository.
- `--region`: The Google Cloud region. To set the `region` attribute: * provide the argument…
- `--connection`: Connection ID. To set the `connection` attribute: * provide the argument…

Flags: `--async`

### `delete`  ⚠️ write

Delete a Cloud Build Repository.

```bash
gcloud builds repositories delete REPOSITORY
gcloud builds repositories delete my-repo --connection=my-conn --region=us-central1
```

- `--region`: The Google Cloud region. To set the `region` attribute: * provide the argument…
- `--connection`: Connection ID. To set the `connection` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a Cloud Build Repository.

```bash
gcloud builds repositories describe REPOSITORY
gcloud builds repositories describe --region=us-central1
```

- `--region`: The Google Cloud region. To set the `region` attribute: * provide the argument…

Flags: `--connection`

### `list`

List all Cloud Build repositories in a connection.

```bash
gcloud builds repositories list --connection
gcloud builds repositories list --connection=my-conn --region=us-central1
```

- `--connection`: ID of the connection or fully qualified identifier for the connection. To set…
- `--region`: The Google Cloud region. To set the `region` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

# `gcloud developer-connect connections git-repository-links`

Manage git repository link resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a git repository link.

```bash
gcloud developer-connect connections git-repository-links create GIT_REPOSITORY_LINK --clone-uri
gcloud developer-connect connections git-repository-links create my-git-repository-link --clone-uri=https://github.com/my-org/my-repo.git --connection=my-connection --location=us-central1
gcloud developer-connect connections git-repository-links create projects/my-project/locations/us-central1/connections/my-connection/gitRepositoryLinks/my-git-repository-link --clone-uri=https://github.com/my-org/my-repo.git --location=us-central1
```

- `--clone-uri`: Git Clone URI.
- `--location`: The location id of the gitRepositoryLink resource. To set the `location`…
- `--connection`: The connection id of the gitRepositoryLink resource. To set the `connection`…

Flags: `--annotations`, `--async`, `--etag`, `--labels`, `--request-id`, `--validate-only`

### `delete`  ⚠️ write

Delete a single git repository link.

```bash
gcloud developer-connect connections git-repository-links delete GIT_REPOSITORY_LINK
gcloud developer-connect connections git-repository-links delete my-git-repository-link --connection=my-connection --location=us-central1
```

- `--location`: The location id of the gitRepositoryLink resource. To set the `location`…
- `--connection`: The connection id of the gitRepositoryLink resource. To set the `connection`…

Flags: `--async`, `--etag`, `--request-id`, `--validate-only`

### `describe`

Get details of a single git repository link.

```bash
gcloud developer-connect connections git-repository-links describe GIT_REPOSITORY_LINK
gcloud developer-connect connections git-repository-links describe my-git-repository-link --connection=my-connection --location=us-central1-a
```

- `--location`: The location id of the gitRepositoryLink resource. To set the `location`…
- `--connection`: The connection id of the gitRepositoryLink resource. To set the `connection`…

### `fetch-read-token`  ⚠️ write

Fetch the read token of a given gitRepositoryLink.

```bash
gcloud developer-connect connections git-repository-links fetch-read-token GIT_REPOSITORY_LINK
gcloud developer-connect connections git-repository-links fetch-read-token fetch-read-token my-git-repository-link --connection=my-connection --location=us-central1 --project=my-project
```

- `--location`: The location id of the gitRepositoryLink resource. To set the `location`…
- `--connection`: The connection id of the gitRepositoryLink resource. To set the `connection`…

### `fetch-read-write-token`  ⚠️ write

Fetch the read/write token of a given gitRepositoryLink.

```bash
gcloud developer-connect connections git-repository-links fetch-read-write-token GIT_REPOSITORY_LINK
gcloud developer-connect connections git-repository-links fetch-read-write-token fetch-read-write-token my-git-repository-link --connection=my-connection --location=us-central1 --project=my-project
```

- `--location`: The location id of the gitRepositoryLink resource. To set the `location`…
- `--connection`: The connection id of the gitRepositoryLink resource. To set the `connection`…

### `list`

List all git repository links in a connection.

```bash
gcloud developer-connect connections git-repository-links list --connection
gcloud developer-connect connections git-repository-links list --connection=my-connection --location=us-central1
```

- `--connection`: ID of the connection or fully qualified identifier for the connection. To set…
- `--location`: The location id of the connection resource. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

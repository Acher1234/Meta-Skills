# `gcloud apigee developers`

Manage Apigee developers. Back to [index](index.md).

### `describe`

Describe an Apigee developer.

```bash
gcloud apigee developers describe DEVELOPER
gcloud apigee developers describe larry@example.com
gcloud apigee developers describe larry@example.com --organization=my-org --format=json
```

- `--organization`: Apigee organization containing the developer. If unspecified, the Cloud…

### `list`

List Apigee developers by email address.

```bash
gcloud apigee developers list
gcloud apigee developers list
gcloud apigee developers list --organization=my-org --format=json
```

- `--organization`: ID of the organization or fully qualified identifier for the organization. To…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

# `gcloud apigee applications`

Manage third-party applications which call Apigee API proxies. Back to [index](index.md).

### `describe`

Describe an Apigee application.

```bash
gcloud apigee applications describe APPLICATION
gcloud apigee applications describe 46d6151e-0000-4dfa-b9c7-c03b8b58bb2f
gcloud apigee applications describe 46d6151e-0000-4dfa-b9c7-c03b8b58bb2f --organization=my-org --format=json
```

- `--organization`: Apigee organization containing the application. If unspecified, the Cloud…

### `list`

List Apigee applications.

```bash
gcloud apigee applications list
gcloud apigee applications list
gcloud apigee applications list --developer=horse@example.com --organization=my-org --format=json
```

- `--developer`: ID of the developer or fully qualified identifier for the developer. To set…
- `--organization`: Apigee organization containing the developer. If unspecified, the Cloud…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

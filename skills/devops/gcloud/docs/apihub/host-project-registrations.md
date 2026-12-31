# `gcloud apihub host-project-registrations`

Manage Host Project Registration resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Host Project Registration.

```bash
gcloud apihub host-project-registrations create HOST_PROJECT_REGISTRATION --gcp-project
gcloud apihub host-project-registrations create --host-project-registration=my-registration --gcp-project=my-gcp-project --project=my-project --location=us-central1
```

- `--gcp-project`: Google cloud project name in the format: "projects/abc" or "projects/123". As…
- `--location`: The location id of the hostProjectRegistration resource. To set the `location`…

### `describe`

Describe a Host Project Registration.

```bash
gcloud apihub host-project-registrations describe HOST_PROJECT_REGISTRATION
gcloud apihub host-project-registrations describe my-registration --project=my-project --location=us-central1
```

- `--location`: The location id of the hostProjectRegistration resource. To set the `location`…

### `list`

List Host Project Registrations.

```bash
gcloud apihub host-project-registrations list --location
gcloud apihub host-project-registrations list --project=my-project --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

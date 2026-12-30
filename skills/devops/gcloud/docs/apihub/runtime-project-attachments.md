# `gcloud apihub runtime-project-attachments`

Manage Runtime Project Attachment resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Runtime Project Attachment.

```bash
gcloud apihub runtime-project-attachments create RUNTIME_PROJECT_ATTACHMENT --runtime-project
gcloud apihub runtime-project-attachments create --runtime-project-attachment=my-attachment --runtime-project=my-runtime-project --project=my-project --location=us-central1
```

- `--runtime-project`: Google cloud project name in the format: "projects/abc" or "projects/123". As…
- `--location`: The location id of the runtimeProjectAttachment resource. To set the…

### `delete`  ⚠️ write

Delete a Runtime Project Attachment.

```bash
gcloud apihub runtime-project-attachments delete RUNTIME_PROJECT_ATTACHMENT
gcloud apihub runtime-project-attachments delete my-attachment --project=my-project --location=us-central1
```

- `--location`: The location id of the runtimeProjectAttachment resource. To set the…

### `describe`

Describe a Runtime Project Attachment.

```bash
gcloud apihub runtime-project-attachments describe RUNTIME_PROJECT_ATTACHMENT
gcloud apihub runtime-project-attachments describe my-attachment --project=my-project --location=us-central1
```

- `--location`: The location id of the runtimeProjectAttachment resource. To set the…

### `list`

List Runtime Project Attachments.

```bash
gcloud apihub runtime-project-attachments list --location
gcloud apihub runtime-project-attachments list --project=my-project --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `lookup`

Lookup a runtime project attachment.

```bash
gcloud apihub runtime-project-attachments lookup --location --service-project
gcloud apihub runtime-project-attachments lookup --service-project=my-service-project --location=us-central1
```

- `--location`: The location of the runtime project attachment.
- `--service-project`: The service project ID to lookup attachment for.

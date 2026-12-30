# `gcloud audit-manager enrollments`

Command group for Audit Manager Enrollments. Back to [index](index.md).

### `add`  ⚠️ write

Enroll a new scope.

```bash
gcloud audit-manager enrollments add (--folder \| --organization \| --project)
gcloud audit-manager enrollments add --project=123 --eligible-gcs-buckets="gs://test-bucket-1,gs://my-bucket-2"
gcloud audit-manager enrollments add --project=123 --location=us-central1 --eligible-gcs-buckets="gs://test-bucket-1,gs://my-bucket-2"
```

- `--folder`: Folder Id to enroll
- `--organization`: Organization Id to enroll
- `--project`: Project Id to enroll
- `--location`: The location where the scope should be enrolled.
- `--eligible-gcs-buckets`: Eligible cloud storage buckets where report and evidence can be uploaded.

Flags: `--endpoint-mode`

# `gcloud iam`

Manage IAM service accounts and keys. Back to [index](index.md).

### `list-grantable-roles`

List IAM grantable roles for a resource.

```bash
gcloud iam list-grantable-roles RESOURCE
gcloud iam list-grantable-roles //cloudresourcemanager.googleapis.com/projects/PROJECT_ID
gcloud iam list-grantable-roles //compute.googleapis.com/projects/example-project/zones/us-central1-f/instances/example-instance
```

Flags: `--filter`, `--page-size`

### `list-testable-permissions`

List IAM testable permissions for a resource.

```bash
gcloud iam list-testable-permissions RESOURCE
```

Flags: `--filter`

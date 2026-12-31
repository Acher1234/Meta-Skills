# `gcloud compute shared-vpc`

Configure shared VPC. Back to [index](index.md).

### `disable`  ⚠️ write

Disable the given project as a shared VPC host.

```bash
gcloud compute shared-vpc disable PROJECT_ID
gcloud compute shared-vpc disable myproject
```

### `enable`  ⚠️ write

Enable the given project as a shared VPC host.

```bash
gcloud compute shared-vpc enable PROJECT_ID
gcloud compute shared-vpc enable myproject
```

### `get-host-project`

Get the shared VPC host project that the given project is associated with.

```bash
gcloud compute shared-vpc get-host-project PROJECT_ID
gcloud compute shared-vpc get-host-project service-project1
```

### `list-associated-resources`

List the resources associated with the given shared VPC host project.

```bash
gcloud compute shared-vpc list-associated-resources PROJECT_ID
gcloud compute shared-vpc list-associated-resources host-project
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

# `gcloud compute shared-vpc associated-projects`

Configure associated projects for Shared VPC networking. Back to [index](index.md).

### `add`  ⚠️ write

Associate the given project with a given shared VPC host project.

```bash
gcloud compute shared-vpc associated-projects add PROJECT_ID --host-project
gcloud compute shared-vpc associated-projects add --host-project=host-project service-project
```

- `--host-project`: The XPN host to add an associated project to

### `list`

List the associated service projects of the given host project.

```bash
gcloud compute shared-vpc associated-projects list PROJECT_ID
gcloud compute shared-vpc associated-projects list host-project
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove`  ⚠️ write

Disassociate the given project from the given shared VPC host project.

```bash
gcloud compute shared-vpc associated-projects remove PROJECT_ID --host-project
gcloud compute shared-vpc associated-projects remove --host-project=host-project service-project
```

- `--host-project`: The XPN host to remove the associated project from

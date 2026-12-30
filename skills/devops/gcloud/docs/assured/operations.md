# `gcloud assured operations`

Read and manipulate Assured Workloads operation resources. Back to [index](index.md).

### `describe`

Describe Assured Workloads operations.

```bash
gcloud assured operations describe OPERATION
gcloud assured operations describe organizations/ORGANIZATION_ID/locations/us-central1/operations/456
```

- `--location`: The location for the operation. To set the `location` attribute: * provide the…

Flags: `--organization`

### `list`

List all Assured Workloads operations that belong to a given parent organization.

```bash
gcloud assured operations list --location --organization
gcloud assured operations list organizations/ORGANIZATION_ID/locations/us-central1 --limit=30 --page-size=10
```

- `--location`: The location of the Assured Workloads operations. For a current list of…
- `--organization`: The parent organization of the Assured Workloads operations, provided as an…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…
- `--page-size`: Some services group resource list output into pages. This flag specifies the…

Flags: `--filter`, `--sort-by`, `--uri`

# `gcloud assured workloads violations`

Read and list Assured Workloads Violations. Back to [index](index.md).

### `acknowledge`  ⚠️ write

Acknowledge an existing Assured Workloads compliance violation.

```bash
gcloud assured workloads violations acknowledge VIOLATION --comment
gcloud assured workloads violations acknowledge organizations/ORGANIZATION_ID/locations/us-central1/workloads/456/violations/789 --comment="test ack"
```

- `--comment`: Business justification used added to acknowledge a violation.
- `--location`: The location for the violation. To set the `location` attribute: * provide the…

Flags: `--acknowledge-type`, `--organization`, `--workload`

### `describe`

Describe an Assured Workloads compliance violation.

```bash
gcloud assured workloads violations describe VIOLATION
gcloud assured workloads violations describe organizations/ORGANIZATION_ID/locations/us-central1/workloads/456/violations/789
```

- `--location`: The location for the violation. To set the `location` attribute: * provide the…

Flags: `--organization`, `--workload`

### `list`

List all Assured Workloads violations that belong to a assured workloads environment.

```bash
gcloud assured workloads violations list --location --organization --workload
gcloud assured workloads violations list --organization=123 --location=us-central1 --workload=w123 --limit=30 --page-size=10
```

- `--location`: The location of the Assured Workloads environments. For a current list of…
- `--organization`: The parent organization of the Assured Workloads environments, provided as an…
- `--workload`: The parent workload of the Assured Workloads violations, provided as workload…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…
- `--page-size`: Some services group resource list output into pages. This flag specifies the…

Flags: `--filter`, `--sort-by`, `--uri`

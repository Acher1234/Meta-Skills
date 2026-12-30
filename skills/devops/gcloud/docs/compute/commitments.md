# `gcloud compute commitments`

Manage Compute Engine commitments. Back to [index](index.md).

### `create`  ⚠️ write

Create Compute Engine commitments.

```bash
gcloud compute commitments create COMMITMENT --plan
gcloud compute commitments create commitment-1 --plan=12-month --resources=memory=9GB,vcpu=4 --region=us-central1
```

- `--plan`: Duration of the commitment. _PLAN_ must be one of: *12-month*, *36-month*.
- `--region`: Region of the commitment to create. If not specified, you might be prompted to…
- `--resources`: Resources to be included in the commitment. For details and examples of valid…

Flags: `--accelerator`, `--auto-renew`, `--custom-end-time`, `--existing-reservation`, `--local-ssd`, `--machine-type`, `--merge-source-commitments`, `--min-cpu-platform`, `--require-specific-reservation`, `--reservation`, `--reservation-zone`, `--reservations-from-file`, `--resource-manager-tags`, `--resource-policies`, `--resources-accelerator`, `--share-setting`, `--share-with`, `--split-source-commitment`, `--type`, `--vm-count`

### `create-license`  ⚠️ write

Create Compute Engine license-based commitments.

```bash
gcloud compute commitments create-license COMMITMENT --amount --license --plan
gcloud compute commitments create-license commitment-1 --plan=36-month --license=https://www.googleapis.com/compute/v1/projects/suse-sap-cloud/global/licenses/sles-sap-12 --region=us-central1 --amount=1 --cores-per-license=1-2
```

- `--plan`: Duration of the commitment. _PLAN_ must be one of: *12-month*, *36-month*.
- `--license`: Fully qualified URI of the applicable license to associate with the license…
- `--amount`: Total number of licenses to purchase for the commitment, formatted as a…
- `--region`: Region of the commitment to create. If not specified, you might be prompted to…
- `--cores-per-license`: Core range of the instance. Must be one of: `1-2`, `3-4`, `5+`. Required for…

### `describe`

Describe a Compute Engine commitment.

```bash
gcloud compute commitments describe COMMITMENT
gcloud compute commitments describe commitment-1 --region=us-central1
```

- `--region`: Region of the commitment to describe. If not specified, you might be prompted…

### `list`

List Compute Engine commitments.

```bash
gcloud compute commitments list [NAME …]
gcloud compute commitments list
```

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update Compute Engine commitments.

```bash
gcloud compute commitments update COMMITMENT
gcloud compute commitments update commitment-1 --auto-renew --region=us-central1
gcloud compute commitments update commitment-1 --no-auto-renew --region=us-central1
```

- `--region`: Region of the commitment to update. If not specified, you might be prompted to…
- `--auto-renew`: Automatic renewal configuration for the compute commitment. When set, the…

Flags: `--custom-end-time`, `--plan`

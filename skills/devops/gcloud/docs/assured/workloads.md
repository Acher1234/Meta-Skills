# `gcloud assured workloads`

Read and manipulate Assured Workloads resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Assured Workloads environment.

```bash
gcloud assured workloads create [WORKLOAD] --location --organization
gcloud assured workloads create --organization=123 --location=us-central1 --display-name=Test-Workload --compliance-regime=FEDRAMP_MODERATE --billing-account=billingAccounts/456 --next-rotation-time=2020-12-30T10:15:00.00Z --rotation-period=172800s --labels=LabelKey1=LabelValue1,LabelKey2=LabelValue2 --provisioned-resources-parent=folders/FOLDER_ID --resource-settings=consumer-project-id=my-custom-id --external-identifier=external-id
gcloud assured workloads create --organization=123 --location=me-central2 --display-name=Test-Workload --compliance-regime=ASSURED_WORKLOADS_FOR_PARTNERS --partner=SOVEREIGN_CONTROLS_BY_CNTXT --partner-services-billing-account=billingAccounts/01BF3F-2C6DE5-30C607 --partner-permissions=data-logs-viewer=true --billing-account=billingAccounts/456 --next-rotation-time=2020-12-30T10:15:00.00Z --rotation-period=172800s --labels=LabelKey1=LabelValue1,LabelKey2=LabelValue2 --provisioned-resources-parent=folders/FOLDER_ID --resource-settings=consumer-project-id=my-custom-id  --external-identifier=external-id
```

- `--location`: The location of the Assured Workloads environment. For a current list of…
- `--organization`: The parent organization of the Assured Workloads environment, provided as an…
- `--display-name`: The display name of the new Assured Workloads environment (V1).
- `--compliance-regime`: The compliance regime of the new Assured Workloads environment (V1).…
- `--billing-account`: The billing account of the new Assured Workloads environment, for example,…

Flags: `--async`, `--cloud-control-config`, `--cloud-control-configs-from-file`, `--cmek-dedicated-project-config`, `--cmek-key-ring`, `--description`, `--enable-sovereign-controls`, `--external-identifier`, `--framework`, `--framework-major-revision`, `--kaj-enrollment-type`, `--labels`, `--new-folder-config`, `--new-project-config`, `--next-rotation-time`, `--partner`, `--partner-permissions`, `--partner-services-billing-account`, `--provisioned-resources-parent`, `--resource-settings` (+5 more: `--help`)

### `delete`  ⚠️ write

Delete Assured Workloads environment.

```bash
gcloud assured workloads delete WORKLOAD
gcloud assured workloads delete organizations/ORGANIZATION_ID/locations/us-central1/workloads/456 --etag=789
gcloud assured workloads delete 456 --organization=123 --location=us-central1 --etag=789
```

- `--location`: The location for the workload. To set the `location` attribute: * provide the…
- `--etag`: The etag acquired by reading the Assured Workloads environment.
- `--organization`: The parent organization for the workload. To set the `organization` attribute:…

Flags: `--async`, `--version`

### `describe`

Describe Assured Workloads environment.

```bash
gcloud assured workloads describe WORKLOAD
gcloud assured workloads describe organizations/ORGANIZATION_ID/locations/us-central1/workloads/456
gcloud assured workloads describe organizations/ORGANIZATION_ID/locations/us-central1/workloads/456 --version=v2
```

- `--location`: The location for the workload. To set the `location` attribute: * provide the…
- `--version`: Assured Workloads API version to use. Options are v1 and v2. Defaults to v1.…

Flags: `--organization`

### `enable-resource-monitoring`  ⚠️ write

Enables Resource Monitoring for an Assured Workloads environment.

```bash
gcloud assured workloads enable-resource-monitoring WORKLOAD
gcloud assured workloads enable-resource-monitoring organizations/ORGANIZATION_ID/locations/us-central1/workloads/456
```

- `--location`: The location for the workload. To set the `location` attribute: * provide the…

Flags: `--organization`

### `list`

List all Assured Workloads environments that belong to a given parent organization.

```bash
gcloud assured workloads list --location --organization
gcloud assured workloads list --organization=123 --location=us-central1
gcloud assured workloads list --organization=123 --location=us-central1 --version=v2
```

- `--location`: The location of the Assured Workloads environments. For a current list of…
- `--organization`: The parent organization of the Assured Workloads environments, provided as an…
- `--version`: Assured Workloads API version to use. Options are v1 and v2. Defaults to v1.…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update Assured Workloads environments.

```bash
gcloud assured workloads update WORKLOAD
gcloud assured workloads update organizations/ORGANIZATION_ID/locations/us-central1/workloads/456 --display-name=Test-Workload-2 --labels=dept=sec,env=prod --etag=789
gcloud assured workloads update 456 --organization=123 --location=us-central1 --display-name=Test-Workload-2 --etag=789
```

- `--location`: The location for the workload. To set the `location` attribute: * provide the…
- `--display-name`: The new display name of the Assured Workloads environment (V1).
- `--labels`: The new labels of the Assured Workloads environment, for example,…
- `--etag`: The etag acquired by reading the Assured Workloads environment before updating.
- `--organization`: The parent organization for the workload. To set the `organization` attribute:…

Flags: `--async`, `--cloud-control-config`, `--cloud-control-configs-from-file`, `--framework-major-revision`, `--kaj-enrollment-type`, `--version`, `--violation-notifications-enabled`

# `gcloud compute advice`

Provides recommendation on optimal allocation of resources according to a flexible specifications. Back to [index](index.md).

### `calendar-mode`  ⚠️ write

Recommends the optimal time window and zone for Future Reservations.

```bash
gcloud compute advice calendar-mode
gcloud compute advice calendar-mode
gcloud compute advice calendar-mode --region=fake-region --location-policy=fake-zone-1=DENY,fake-zone-2=ALLOW --tpu-version=V5E --chip-count=16 --workload-type=BATCH --duration-range=min=30d,max=90d --start-time-range=from=2025-02-25,to=2025-06-25
```

- `--region`: Region of the resources to get advice on. If not specified, you might be…
- `--location-policy`: Policy for which zones to include or exclude when looking for the optimal time…
- `--tpu-version`: The version of Cloud TPU to reserve. _TPU_VERSION_ must be one of: *V5E*:::…
- `--chip-count`: The number of chips to check for availability.
- `--workload-type`: Type of the workload that will be running on the reserved TPUs.…

Flags: `--duration-range`, `--local-ssd`, `--machine-type`, `--start-time-range`, `--vm-count`

### `capacity`  ⚠️ write

Get capacity advice for Compute Engine resources.

```bash
gcloud compute advice capacity (--instance-flexibility-policy) --provisioning-model --size --target-distribution-shape
gcloud compute advice capacity             --region="us-central1"             --provisioning-model="SPOT"             --size=100             --instance-selection-machine-types="n2-standard-32"             --target-distribution-shape="any-single-zone"
gcloud compute advice capacity             --region="us-central1"             --provisioning-model="SPOT"             --size=50             --instance-selection="name=my-selection,machine-type=e2-standard-8,machine-type=e2-standard-16"             --target-distribution-shape="any"             --zones="us-central1-a,us-central1-b"
```

- `--instance-flexibility-policy`: Specifies the instance flexibility policy. This policy lets you define one or…
- `--provisioning-model`: Specifies the provisioning model. _PROVISIONING_MODEL_ must be one of:…
- `--size`: The total number of VMs being requested in the capacity query.
- `--target-distribution-shape`: Defines the distribution requirement for the requested VMs.…
- `--region`: Region of the resources to get advice on. If not specified, you might be…

Flags: `--accelerator-topology`, `--instance-selection`, `--instance-selection-machine-types`, `--max-run-duration`, `--zones`

### `capacity-history`  ⚠️ write

Show historical data on Spot VMs preemption and price.

```bash
gcloud compute advice capacity-history --machine-type --provisioning-model (--region \| --zone) --types
gcloud compute advice capacity-history             --provisioning-model=SPOT             --machine-type=n2-standard-32             --types=PRICE             --region=us-central1
gcloud compute advice capacity-history             --provisioning-model=SPOT             --machine-type=n2-standard-32             --types=PREEMPTION,PRICE             --zone=us-central1-a
```

- `--region`: Region of the advice to get history. If not specified, you might be prompted…
- `--zone`: The zone to query within the specified region, for example, `us-central1-a`.…
- `--provisioning-model`: Specifies the provisioning model. _PROVISIONING_MODEL_ must be (only one value…
- `--machine-type`: The machine type for the VM, such as `n2-standard-4`.
- `--types`: Specifies types of the request query. _HISTORY_TYPE_ must be one of:…

# `gcloud workbench instances`

Workbench Instances command group. Back to [instances](../instances.md).

### `update`  ⚠️ write

Updates a workbench instance.

```bash
gcloud workbench instances update INSTANCE
gcloud workbench instances update example-instance --machine-type=n1-standard-8 --location=us-central1-a
gcloud workbench instances update example-instance --labels=k1=v1,k2=v2 --location=us-central1-a
```

- `--location`: Google Cloud location of this environment…
- `--machine-type`: The [Compute Engine machine…
- `--labels`: Labels to apply to this instance. These can be later modified by the setLabels…

Flags: `--accelerator-core-count`, `--accelerator-type`, `--async`, `--container-repository`, `--container-tag`, `--custom-gpu-driver-path`, `--data-disk-resource-policies`, `--install-gpu-driver`, `--metadata`, `--shielded-integrity-monitoring`, `--shielded-secure-boot`, `--shielded-vtpm`, `--tags`

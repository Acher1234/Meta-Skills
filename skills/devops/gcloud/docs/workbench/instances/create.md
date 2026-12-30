# `gcloud workbench instances`

Workbench Instances command group. Back to [instances](../instances.md).

### `create`  ⚠️ write

Creates a workbench instance.

```bash
gcloud workbench instances create INSTANCE
gcloud workbench instances create example-instance --vm-image-project=cloud-notebooks-managed --vm-image-family=workbench-instances --machine-type=n1-standard-4 --location=us-central1-b
gcloud workbench instances create example-instance --vm-image-project=cloud-notebooks-managed --vm-image-name=workbench-instances-v20230925-debian-11-py310 --machine-type=n1-standard-4 --location=us-central1-b
```

- `--location`: Google Cloud location of this environment…
- `--vm-image-project`: The ID of the Google Cloud project that this VM image belongs to. Format:…
- `--vm-image-family`: Use this VM image family to find the image; the newest image in this family…
- `--machine-type`: The [Compute Engine machine…
- `--vm-image-name`: Use this VM image name to find the image.

Flags: `--accelerator-core-count`, `--accelerator-type`, `--async`, `--boot-disk-encryption`, `--boot-disk-encryption-key-keyring`, `--boot-disk-encryption-key-location`, `--boot-disk-encryption-key-project`, `--boot-disk-kms-key`, `--boot-disk-size`, `--boot-disk-type`, `--confidential-compute-type`, `--container-repository`, `--container-tag`, `--custom-gpu-driver-path`, `--data-disk-encryption`, `--data-disk-encryption-key-keyring`, `--data-disk-encryption-key-location`, `--data-disk-encryption-key-project`, `--data-disk-kms-key`, `--data-disk-resource-policies` (+24 more: `--help`)

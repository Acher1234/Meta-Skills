# `gcloud compute instances bulk`

Manipulate multiple Compute Engine virtual machines with single command executions. Back to [index](index.md).

### `create`  ⚠️ write

Create multiple Compute Engine virtual machines.

```bash
gcloud compute instances bulk create (--name-pattern \| --predefined-names) (--region \| --zone)
gcloud compute instances bulk create --predefined-names=example-instance-1,example-instance-2,example-instance-3 --zone=us-central1-a
```

- `--region`: Region in which to create the Compute Engine virtual machines. Compute Engine…
- `--zone`: Zone in which to create the Compute Engine virtual machines. A list of zones…
- `--name-pattern`: Name pattern for generating instance names. Specify a pattern with a single…
- `--predefined-names`: List of predefined names for the Compute Engine virtual machines being…

Flags: `--accelerator`, `--async`, `--boot-disk-auto-delete`, `--boot-disk-device-name`, `--boot-disk-interface`, `--boot-disk-kms-key`, `--boot-disk-kms-keyring`, `--boot-disk-kms-location`, `--boot-disk-kms-project`, `--boot-disk-provisioned-iops`, `--boot-disk-provisioned-throughput`, `--boot-disk-size`, `--boot-disk-type`, `--can-ip-forward`, `--confidential-compute`, `--confidential-compute-type`, `--count`, `--create-disk`, `--custom-cpu`, `--custom-extensions` (+72 more: `--help`)

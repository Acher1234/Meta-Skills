# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `create`  ⚠️ write

Create Compute Engine virtual machine instances.

```bash
gcloud compute instances create INSTANCE_NAMES …
gcloud compute instances create example-instance --image-family=rhel-8 --image-project=rhel-cloud --zone=us-central1-a
gcloud compute instances create example-instance-1 example-instance-2 example-instance-3 --zone=us-central1-a
```

- `--zone`: Zone of the instances to create. If not specified and the `compute/zone`…
- `--image-family`: The image family for the operating system that the boot disk will be…
- `--image-project`: The Google Cloud project against which all image and image family references…

Flags: `--accelerator`, `--address`, `--async`, `--availability-domain`, `--boot-disk-auto-delete`, `--boot-disk-device-name`, `--boot-disk-interface`, `--boot-disk-kms-key`, `--boot-disk-kms-keyring`, `--boot-disk-kms-location`, `--boot-disk-kms-project`, `--boot-disk-provisioned-iops`, `--boot-disk-provisioned-throughput`, `--boot-disk-size`, `--boot-disk-type`, `--can-ip-forward`, `--confidential-compute`, `--confidential-compute-type`, `--create-disk`, `--csek-key-file` (+91 more: `--help`)

# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `describe`

Describe a virtual machine instance.

```bash
gcloud compute instances describe INSTANCE_NAME
gcloud compute instances describe test-instance
gcloud compute instances describe test-instance --format="yaml(name,status,disks)"
```

- `--zone`: Zone of the instance to describe. If not specified, you might be prompted to…

# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `set-machine-resources`  ⚠️ write

Set machine resources for a Compute Engine virtual machine instance.

```bash
gcloud compute instances set-machine-resources INSTANCE_NAME
gcloud compute instances set-machine-resources my-instance --zone=us-central1-a --accelerator-type=nvidia-h100-8gb --accelerator-count=2
```

- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…
- `--accelerator-type`: The type of accelerator to attach to the instance.
- `--accelerator-count`: The number of accelerators to attach to the instance.

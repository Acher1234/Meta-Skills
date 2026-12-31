# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `set-machine-type`  ⚠️ write

Set machine type for Compute Engine virtual machines.

```bash
gcloud compute instances set-machine-type INSTANCE_NAME
gcloud compute instances set-machine-type example-instance --zone=us-central1-b --machine-type=n1-standard-4
```

- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…
- `--machine-type`: Specifies the machine type used for the instances. To get a list of available…

Flags: `--custom-cpu`, `--custom-extensions`, `--custom-memory`, `--custom-vm-type`

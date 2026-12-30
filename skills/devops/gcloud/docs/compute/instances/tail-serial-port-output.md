# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `tail-serial-port-output`  ⚠️ write

Periodically fetch new output from a virtual machine instance's serial port and display it as it becomes available.

```bash
gcloud compute instances tail-serial-port-output INSTANCE_NAME
gcloud compute instances tail-serial-port-output example-instance --zone=us-central1-b
```

- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…

Flags: `--port`

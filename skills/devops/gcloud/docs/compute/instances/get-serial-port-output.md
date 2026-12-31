# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `get-serial-port-output`

Read output from a virtual machine instance's serial port.

```bash
gcloud compute instances get-serial-port-output INSTANCE_NAME
gcloud compute instances get-serial-port-output example-instance --zone=us-central1-b
```

- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…

Flags: `--port`, `--start`

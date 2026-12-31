# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `simulate-maintenance-event`  ⚠️ write

Simulate host maintenance of VM instances.

```bash
gcloud compute instances simulate-maintenance-event INSTANCE_NAMES …
gcloud compute instances simulate-maintenance-event test-instance --zone=us-east1-d
```

- `--zone`: Zone of the instances to operate on. If not specified, you might be prompted…

Flags: `--async`, `--with-extended-notifications`

# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `delete-access-config`  ⚠️ write

Delete an access configuration from a virtual machine network interface.

```bash
gcloud compute instances delete-access-config INSTANCE_NAME
gcloud compute instances delete-access-config example-instance --zone=us-central1-a
```

- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…

Flags: `--access-config-name`, `--network-interface`

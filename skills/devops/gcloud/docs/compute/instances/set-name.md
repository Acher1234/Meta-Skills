# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `set-name`  ⚠️ write

Set the name of a Compute Engine virtual machine.

```bash
gcloud compute instances set-name INSTANCE_NAME --new-name
gcloud compute instances set-name instance-1 --new-name=instance-2
```

- `--new-name`: Specifies the new name of the instance.
- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…

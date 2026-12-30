# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `remove-metadata`  ⚠️ write

Remove instance metadata.

```bash
gcloud compute instances remove-metadata INSTANCE_NAME
gcloud compute instances remove-metadata test-instance --keys=important-data,useless-data
```

- `--zone`: Zone of the instance to set metadata on. If not specified, you might be…
- `--keys`: The keys of the entries to remove.

Flags: `--all`

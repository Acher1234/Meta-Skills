# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `remove-tags`  ⚠️ write

Remove tags from Compute Engine virtual machine instances.

```bash
gcloud compute instances remove-tags INSTANCE_NAME (--all \| --tags)
gcloud compute instances remove-tags test-instance --tags=tag-1,tag-2
```

- `--all`: Remove all tags from the instance.
- `--tags`: Specifies strings to be removed from the instance tags. Multiple tags can be…
- `--zone`: Zone of the instance to set tags on. If not specified, you might be prompted…

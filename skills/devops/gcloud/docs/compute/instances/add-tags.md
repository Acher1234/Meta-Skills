# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `add-tags`  ⚠️ write

Add tags to Compute Engine virtual machine instances.

```bash
gcloud compute instances add-tags INSTANCE_NAME --tags
gcloud compute instances add-tags test-instance --tags=tag-1,tag-2
```

- `--tags`: Specifies strings to be attached to the instance for later identifying the…
- `--zone`: Zone of the instance to set tags on. If not specified, you might be prompted…

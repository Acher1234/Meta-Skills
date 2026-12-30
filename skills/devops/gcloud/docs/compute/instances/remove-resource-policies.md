# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `remove-resource-policies`  ⚠️ write

Remove resource policies from Compute Engine VM instances.

```bash
gcloud compute instances remove-resource-policies INSTANCE_NAME --resource-policies
```

- `--resource-policies`: A list of resource policy names to be removed from the instance. The policies…
- `--zone`: Zone of the instance to remove resource policies from. If not specified, you…

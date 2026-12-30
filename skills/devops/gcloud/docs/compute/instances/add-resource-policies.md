# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `add-resource-policies`  ⚠️ write

Add resource policies to Compute Engine VM instances.

```bash
gcloud compute instances add-resource-policies INSTANCE_NAME --resource-policies
```

- `--resource-policies`: A list of resource policy names to be added to the instance. The policies must…
- `--zone`: Zone of the instance to add resource policies to. If not specified, you might…

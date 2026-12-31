# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `remove-labels`  ⚠️ write

Remove labels from Google Compute Engine virtual machine instances.

```bash
gcloud compute instances remove-labels INSTANCE_NAME (--all \| --labels)
gcloud compute instances remove-labels example-instance --labels=k0,k1
gcloud compute instances list --filter='labels.k1:v2'
```

- `--all`: If set, removes all existing key-value labels from the specified resource.
- `--labels`: Comma-separated list of label keys to remove from the resource.
- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…

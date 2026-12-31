# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `add-labels`  ⚠️ write

Add labels to Google Compute Engine virtual machine instances.

```bash
gcloud compute instances add-labels INSTANCE_NAME --labels
gcloud compute instances add-labels example-instance --labels=k0=v0,k1=v1
gcloud compute instances list --filter='labels.k1:v2'
```

- `--labels`: A list of labels to add.
- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…

# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `get-shielded-identity`

Get the Shielded identity for a Compute Engine instance.

```bash
gcloud compute instances get-shielded-identity INSTANCE_NAME
gcloud compute instances get-shielded-identity example-instance --zone=us-central1-b
```

- `--zone`: Zone of the instance to describe the Shielded identity of. If not specified,…

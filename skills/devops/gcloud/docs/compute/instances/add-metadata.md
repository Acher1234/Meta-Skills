# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `add-metadata`  ⚠️ write

Add or update instance metadata.

```bash
gcloud compute instances add-metadata INSTANCE_NAME
gcloud compute instances add-metadata test-instance --metadata=important-data="2 plus 2 equals 4"
gcloud compute instances add-metadata test-instance --metadata=important-data="2 plus 2 equals 4",unimportant-data=zero
```

- `--zone`: Zone of the instance to set metadata on. If not specified, you might be…
- `--metadata`: Metadata to be made available to the guest operating system running on the…

Flags: `--metadata-from-file`

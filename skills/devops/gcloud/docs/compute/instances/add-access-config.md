# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `add-access-config`  ⚠️ write

Create a Compute Engine virtual machine access configuration.

```bash
gcloud compute instances add-access-config INSTANCE_NAME
gcloud compute instances add-access-config example-instance --zone=us-central1-a
gcloud compute instances add-access-config example-instance --zone=us-central1-a --address=123.456.789.123
```

- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…
- `--address`: Specifies the external IP address of the new access configuration. If this is…

Flags: `--access-config-name`, `--network-interface`, `--network-tier`, `--public-ptr`, `--public-ptr-domain` (+2 more: `--help`)

# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `export`

Export a Compute Engine virtual machine instance's configuration to a file.

```bash
gcloud compute instances export INSTANCE
gcloud compute instances export my-instance --destination=<path-to-file>
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `update-from-file`  ⚠️ write

Update a Compute Engine virtual machine instance using a configuration file.

```bash
gcloud compute instances update-from-file INSTANCE_NAME
gcloud compute instances update-from-file my-instance --source=<path-to-file>
```

- `--zone`: Zone of the instance to update. If not specified, you might be prompted to…
- `--source`: Path to a YAML file containing configuration export data. Alternatively, you…

Flags: `--discard-local-ssd`, `--minimal-action`, `--most-disruptive-allowed-action`

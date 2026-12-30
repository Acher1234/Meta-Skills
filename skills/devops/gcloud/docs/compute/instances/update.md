# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `update`  ⚠️ write

Update a Compute Engine virtual machine.

```bash
gcloud compute instances update INSTANCE_NAME
gcloud compute instances update example-instance --zone=us-central1-a --update-labels=k0=value1,k1=value2 --remove-labels=k3
gcloud compute instances list --filter='labels.k1:value2'
```

- `--zone`: Zone of the instance to update. If not specified, you might be prompted to…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags: `--deletion-protection`, `--enable-display-device`, `--expose-host-topology`, `--graceful-shutdown`, `--graceful-shutdown-max-duration`, `--identity`, `--identity-certificate`, `--identity-type`, `--min-cpu-platform`, `--most-disruptive-allowed-action`, `--node`, `--node-affinity-file`, `--node-group`, `--shielded-integrity-monitoring`, `--shielded-learn-integrity-policy`, `--shielded-secure-boot`, `--shielded-vtpm` (+2 more: `--help`)

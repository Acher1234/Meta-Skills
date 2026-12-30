# `gcloud compute instance-groups managed`

Read and manipulate Compute Engine managed instance groups. Back to [instance-groups.managed](../instance-groups.managed.md).

### `create`  ⚠️ write

Create a Compute Engine managed instance group.

```bash
gcloud compute instance-groups managed create NAME --size --template
gcloud compute instance-groups managed create example-managed-instance-group --zone=us-central1-a --template=example-global-instance-template --size=1
gcloud compute instance-groups managed create example-managed-instance-group --zone=us-central1-a --template=projects/example-project/regions/us-central1/instanceTemplates/example-regional-instance-template --size=1
```

- `--template`: Specifies the instance template to use when creating new instances. An…
- `--size`: Initial number of instances you want in this group.
- `--region`: Region of the managed instance group to create. If not specified, you might be…
- `--zone`: Zone of the managed instance group to create. If not specified, you might be…

Flags: `--action-on-vm-failed-health-check`, `--base-instance-name`, `--default-action-on-vm-failure`, `--description`, `--force-update-on-repair`, `--health-check`, `--http-health-check`, `--https-health-check`, `--initial-delay`, `--instance-flexibility-policy`, `--instance-redistribution-type`, `--instance-selection`, `--instance-selection-machine-types`, `--list-managed-instances-results`, `--on-repair-allow-changing-zone`, `--standby-policy-initial-delay`, `--standby-policy-mode`, `--stateful-disk`, `--stateful-external-ip`, `--stateful-internal-ip` (+13 more: `--help`)

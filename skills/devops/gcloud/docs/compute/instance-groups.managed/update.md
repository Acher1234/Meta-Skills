# `gcloud compute instance-groups managed`

Read and manipulate Compute Engine managed instance groups. Back to [instance-groups.managed](../instance-groups.managed.md).

### `update`  ⚠️ write

Update a Compute Engine managed instance group.

```bash
gcloud compute instance-groups managed update NAME
```

- `--region`: Region of the managed instance group to update. If not specified, you might be…
- `--zone`: Zone of the managed instance group to update. If not specified, you might be…

Flags: `--action-on-vm-failed-health-check`, `--default-action-on-vm-failure`, `--description`, `--force-update-on-repair`, `--health-check`, `--http-health-check`, `--https-health-check`, `--initial-delay`, `--instance-flexibility-policy`, `--instance-redistribution-type`, `--instance-selection`, `--instance-selection-machine-types`, `--list-managed-instances-results`, `--on-repair-allow-changing-zone`, `--size`, `--standby-policy-initial-delay`, `--standby-policy-mode`, `--stateful-disk`, `--stateful-external-ip`, `--stateful-internal-ip` (+18 more: `--help`)

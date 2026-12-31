# `gcloud compute instance-groups managed`

Read and manipulate Compute Engine managed instance groups. Back to [instance-groups.managed](../instance-groups.managed.md).

### `update-autoscaling`  ⚠️ write

Update autoscaling parameters of a managed instance group.

```bash
gcloud compute instance-groups managed update-autoscaling NAME
gcloud compute instance-groups managed update-autoscaling --mode=only-scale-out
```

- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…
- `--mode`: Set the mode of an autoscaler for a managed instance group. You can turn off…

Flags: `--cpu-utilization-predictive-method`, `--disable-schedule`, `--enable-schedule`, `--max-num-replicas`, `--min-num-replicas`, `--scale-in-control`, `--schedule-cron`, `--schedule-description`, `--schedule-duration-sec`, `--schedule-min-required-replicas`, `--schedule-time-zone`, `--set-schedule`, `--stabilization-period` (+3 more: `--help`)

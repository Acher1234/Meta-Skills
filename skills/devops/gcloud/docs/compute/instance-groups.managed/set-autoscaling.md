# `gcloud compute instance-groups managed`

Read and manipulate Compute Engine managed instance groups. Back to [instance-groups.managed](../instance-groups.managed.md).

### `set-autoscaling`  ⚠️ write

Set autoscaling parameters of a managed instance group.

```bash
gcloud compute instance-groups managed set-autoscaling NAME --max-num-replicas
```

- `--max-num-replicas`: Maximum number of replicas that the autoscaler can provision for the managed…
- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…

Flags: `--cool-down-period`, `--cpu-utilization-predictive-method`, `--custom-metric-utilization`, `--description`, `--min-num-replicas`, `--mode`, `--scale-based-on-cpu`, `--scale-based-on-load-balancing`, `--scale-in-control`, `--schedule-cron`, `--schedule-description`, `--schedule-duration-sec`, `--schedule-min-required-replicas`, `--schedule-time-zone`, `--set-schedule`, `--stabilization-period`, `--stackdriver-metric-filter`, `--stackdriver-metric-single-instance-assignment`, `--stackdriver-metric-utilization-target`, `--stackdriver-metric-utilization-target-type` (+4 more: `--help`)

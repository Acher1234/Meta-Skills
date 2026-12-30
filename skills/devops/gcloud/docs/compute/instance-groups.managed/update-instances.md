# `gcloud compute instance-groups managed`

Read and manipulate Compute Engine managed instance groups. Back to [instance-groups.managed](../instance-groups.managed.md).

### `update-instances`  ⚠️ write

Immediately update selected instances in a Compute Engine managed instance group.

```bash
gcloud compute instance-groups managed update-instances NAME (--all-instances \| --instances)
gcloud compute instance-groups managed update-instances my-group --instances=instance-1,instance2 --minimal-action=none --most-disruptive-allowed-action=restart
```

- `--all-instances`: Immediately apply the configuration update to all instances in the managed…
- `--instances`: Comma-separated list of names or URIs of the VM instances to update within the…
- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…
- `--minimal-action`: Use this flag to minimize disruption as much as possible or to apply a more…

Flags: `--most-disruptive-allowed-action`

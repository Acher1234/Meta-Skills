# `gcloud compute instance-groups managed all-instances-config`

Override instance template settings for all instances in a managed instance group. Back to [index](index.md).

### `delete`  ⚠️ write

Delete values defined in the all-instances configuration of a managed instance group.

```bash
gcloud compute instance-groups managed all-instances-config delete NAME
gcloud compute instance-groups managed all-instances-config delete my-group --metadata=metadata-key --labels=label-key
```

- `--region`: Region of the managed instance group to delete the all instances configuration…
- `--zone`: Zone of the managed instance group to delete the all instances configuration…
- `--metadata`: Remove metadata keys from the group's all instances configuration.
- `--labels`: Remove labels keys from the group's all instances configuration.

### `update`  ⚠️ write

Update the all-instances configuration of a managed instance group.

```bash
gcloud compute instance-groups managed all-instances-config update NAME
gcloud compute instance-groups managed all-instances-config update my-group --metadata=metadata-key=metadata-override-value --labels=qlabel-key=label-override-value
```

- `--region`: Region of the managed instance group to update the all instances configuration…
- `--zone`: Zone of the managed instance group to update the all instances configuration…
- `--metadata`: Add metadata to the group's all instances configuration.
- `--labels`: Add labels to the group's all instances configuration.

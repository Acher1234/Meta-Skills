# `gcloud compute instance-groups managed rolling-action`

Manipulate rolling actions on Compute Engine managed instance groups. Back to [index](index.md).

### `replace`  ⚠️ write

Replaces instances in a managed instance group.

```bash
gcloud compute instance-groups managed rolling-action replace NAME
```

- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…

Flags: `--max-surge`, `--max-unavailable`, `--replacement-method`

### `restart`  ⚠️ write

Restarts instances in a managed instance group.

```bash
gcloud compute instance-groups managed rolling-action restart NAME
```

- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…

Flags: `--max-unavailable`

### `start-update`  ⚠️ write

Updates instances in a managed instance group.

```bash
gcloud compute instance-groups managed rolling-action start-update NAME --version
```

- `--version`: Original instance template resource to be used. Each version has the following…
- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…

Flags: `--canary-version`, `--force`, `--max-surge`, `--max-unavailable`, `--minimal-action`, `--most-disruptive-allowed-action`, `--replacement-method`, `--type`

### `stop-proactive-update`  ⚠️ write

Stop the proactive update process of managed instance group.

```bash
gcloud compute instance-groups managed rolling-action stop-proactive-update NAME
```

- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…

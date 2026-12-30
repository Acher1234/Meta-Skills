# `gcloud workstations`

Manage Cloud Workstations resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a workstation.

```bash
gcloud workstations create WORKSTATION
gcloud workstations create WORKSTATION
```

- `--region`: The name of the region of the workstation. To set the `region` attribute: *…

Flags: `--async`, `--cluster`, `--config`, `--endpoint-mode`, `--env`, `--labels`, `--source-workstation`

### `delete`  ⚠️ write

Delete a workstation.

```bash
gcloud workstations delete WORKSTATION
gcloud workstations delete WORKSTATION
```

- `--region`: The name of the region of the workstation. To set the `region` attribute: *…

Flags: `--async`, `--cluster`, `--config`, `--endpoint-mode`

### `describe`

Describe a workstation.

```bash
gcloud workstations describe WORKSTATION
gcloud workstations describe WORKSTATION
```

- `--region`: The name of the region of the workstation. To set the `region` attribute: *…

Flags: `--cluster`, `--config`, `--endpoint-mode`

### `get-iam-policy`

Get the IAM policy for a workstation.

```bash
gcloud workstations get-iam-policy WORKSTATION
gcloud workstations get-iam-policy WORKSTATION
```

- `--region`: The name of the region of the workstation. To set the `region` attribute: *…

Flags: `--cluster`, `--config`, `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List workstations.

```bash
gcloud workstations list
gcloud workstations list
```

- `--region`: The name of the region of the config. To set the `region` attribute: * provide…

Flags: `--cluster`, `--config`, `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list-usable`

List usable workstations.

```bash
gcloud workstations list-usable
```

- `--region`: The region for the config. To set the `region` attribute: * provide the…

Flags: `--cluster`, `--config`, `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a workstation.

```bash
gcloud workstations set-iam-policy WORKSTATION POLICY_FILE
gcloud workstations set-iam-policy WORKSTATION policy.json
```

- `--region`: The name of the region of the workstation. To set the `region` attribute: *…

Flags: `--cluster`, `--config`, `--endpoint-mode`

### `ssh`  ⚠️ write

SSH into a running workstation.

```bash
gcloud workstations ssh WORKSTATION SSH_ARGS
```

- `--region`: The region for the workstation. To set the `region` attribute: * provide the…

Flags: `--cluster`, `--command`, `--config`, `--endpoint-mode`, `--local-host-port`, `--port`, `--ssh-flag`, `--start-workstation`, `--user`

### `start`  ⚠️ write

Start a workstation.

```bash
gcloud workstations start WORKSTATION
```

- `--region`: The region for the workstation. To set the `region` attribute: * provide the…

Flags: `--async`, `--boost`, `--cluster`, `--config`, `--endpoint-mode`

### `start-tcp-tunnel`  ⚠️ write

Start a tunnel through which a local process can forward TCP traffic to the workstation.

```bash
gcloud workstations start-tcp-tunnel WORKSTATION WORKSTATION_PORT
```

- `--region`: The region for the workstation. To set the `region` attribute: * provide the…

Flags: `--cluster`, `--config`, `--endpoint-mode`, `--local-host-port`, `--start-workstation`

### `stop`  ⚠️ write

Stop a workstation.

```bash
gcloud workstations stop WORKSTATION
```

- `--region`: The region for the workstation. To set the `region` attribute: * provide the…

Flags: `--async`, `--cluster`, `--config`, `--endpoint-mode`

### `update`  ⚠️ write

Update a workstation.

```bash
gcloud workstations update WORKSTATION
```

- `--region`: The region for the workstation. To set the `region` attribute: * provide the…

Flags: `--async`, `--cluster`, `--config`, `--endpoint-mode`, `--pd-disk-size`

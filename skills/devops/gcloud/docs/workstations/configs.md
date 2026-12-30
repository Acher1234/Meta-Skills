# `gcloud workstations configs`

Manage Cloud Workstations configuration resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a workstation configuration.

```bash
gcloud workstations configs create CONFIG
```

- `--region`: The region for the config. To set the `region` attribute: * provide the…

Flags: `--accelerator-count`, `--accelerator-type`, `--allowed-ports`, `--async`, `--boost-config`, `--boot-disk-size`, `--cluster`, `--container-args`, `--container-command`, `--container-custom-image`, `--container-env`, `--container-predefined-image`, `--container-run-as-user`, `--container-working-dir`, `--disable-public-ip-addresses`, `--disable-ssh-to-vm`, `--disable-tcp-connections`, `--disk-archive-timeout`, `--disk-provisioned-iops`, `--disk-provisioned-throughput` (+34 more: `--help`)

### `delete`  ⚠️ write

Delete a workstation configuration.

```bash
gcloud workstations configs delete CONFIG
gcloud workstations configs delete WORKSTATION
```

- `--region`: The name of the region of the config. To set the `region` attribute: * provide…

Flags: `--async`, `--cluster`, `--endpoint-mode`

### `describe`

Describe a config.

```bash
gcloud workstations configs describe CONFIG
gcloud workstations configs describe CONFIG
```

- `--region`: The name of the region of the config. To set the `region` attribute: * provide…

Flags: `--cluster`, `--endpoint-mode`

### `get-iam-policy`

Get the IAM policy for a configuration..

```bash
gcloud workstations configs get-iam-policy CONFIG
gcloud workstations configs get-iam-policy CONFIG
```

- `--region`: The name of the region of the config. To set the `region` attribute: * provide…

Flags: `--cluster`, `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List workstation configurations.

```bash
gcloud workstations configs list
gcloud workstations configs list
```

- `--region`: The name of the region of the cluster. To set the `region` attribute: *…

Flags: `--cluster`, `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a configuration.

```bash
gcloud workstations configs set-iam-policy CONFIG POLICY_FILE
gcloud workstations configs set-iam-policy CONFIG policy.json
```

- `--region`: The name of the region of the config. To set the `region` attribute: * provide…

Flags: `--cluster`, `--endpoint-mode`

### `update`  ⚠️ write

Updates a workstation configuration.

```bash
gcloud workstations configs update CONFIG
```

- `--region`: The region for the config. To set the `region` attribute: * provide the…

Flags: `--accelerator-count`, `--accelerator-type`, `--allowed-ports`, `--async`, `--boost-config`, `--boot-disk-size`, `--cluster`, `--container-args`, `--container-command`, `--container-custom-image`, `--container-env`, `--container-predefined-image`, `--container-run-as-user`, `--container-working-dir`, `--disable-public-ip-addresses`, `--disable-ssh-to-vm`, `--disable-tcp-connections`, `--disk-archive-timeout`, `--disk-provisioned-iops`, `--disk-provisioned-throughput` (+28 more: `--help`)

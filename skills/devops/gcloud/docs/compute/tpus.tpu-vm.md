# `gcloud compute tpus tpu-vm`

List, create, and manage Cloud TPU VM nodes. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Cloud TPU VM node.

```bash
gcloud compute tpus tpu-vm create TPU --version
gcloud compute tpus tpu-vm create my-tpu
gcloud compute tpus tpu-vm create my-tpu --zone=us-central1-a --network=my-tf-network --description='My TPU VM' --version='v2-alpha'
```

- `--version`: Runtime version for the TPU, such as `2.3`. For a list of available versions…
- `--zone`: Zone of the Cloud TPU. If not specified, will use `default` compute/zone. To…
- `--network`: Network that this TPU will be a part of.
- `--description`: Text description of the TPU.

Flags: `--accelerator-type`, `--async`, `--boot-disk`, `--data-disk`, `--internal-ips`, `--labels`, `--metadata`, `--metadata-from-file`, `--preemptible`, `--queue-count`, `--range`, `--reserved`, `--scopes`, `--service-account`, `--shielded-secure-boot`, `--spot`, `--subnetwork`, `--tags`, `--topology`, `--type`

### `delete`  ⚠️ write

Delete a Cloud TPU VM node.

```bash
gcloud compute tpus tpu-vm delete TPU
gcloud compute tpus tpu-vm delete my-tpu --zone=us-central1-b
```

- `--zone`: Zone of the Cloud TPU. If not specified, will use `default` compute/zone. To…

Flags: `--async`

### `describe`

Describe a Cloud TPU VM node.

```bash
gcloud compute tpus tpu-vm describe TPU
gcloud compute tpus tpu-vm describe my-tpu --zone=us-central1-b
```

- `--zone`: Zone of the Cloud TPU. If not specified, will use `default` compute/zone. To…

### `get-guest-attributes`

Retrieve the Guest Attributes for a Cloud TPU VM.

```bash
gcloud compute tpus tpu-vm get-guest-attributes TPU
gcloud compute tpus tpu-vm get-guest-attributes my-tpu --zone=us-central1-b
gcloud compute tpus tpu-vm get-guest-attributes my-tpu --zone=us-central1-b --query-path=lifecycle/event
```

- `--zone`: Zone of the Cloud TPU. If not specified, will use `default` compute/zone. To…
- `--query-path`: Attribute path to query. Can be empty string or of the form `<namespace>/` or…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Cloud TPU VM nodes.

```bash
gcloud compute tpus tpu-vm list
gcloud compute tpus tpu-vm list --zone=us-central1-b
```

- `--zone`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `scp`  ⚠️ write

Copy files to and from a Cloud TPU VM via SCP.

```bash
gcloud compute tpus tpu-vm scp [[USER@]INSTANCE:]SRC … [[USER@]INSTANCE:]DEST
gcloud compute tpus tpu-vm scp ~/my-file my-tpu:
gcloud compute tpus tpu-vm scp ~/my-file my-tpu: --worker=all
```

- `--zone`: Zone of the tpu to scp. If not specified and the `compute/zone` property isn't…
- `--worker`: TPU worker to connect to. The supported value is a single 0-based index of the…

Flags: `--compress`, `--dry-run`, `--force-key-file-overwrite`, `--internal-ip`, `--plain`, `--recurse`, `--scp-flag`, `--ssh-key-expiration`, `--ssh-key-expire-after`, `--ssh-key-file`, `--strict-host-key-checking`

### `ssh`  ⚠️ write

SSH into a Cloud TPU VM.

```bash
gcloud compute tpus tpu-vm ssh [USER@]TPU SSH_ARGS
gcloud compute tpus tpu-vm ssh my-tpu
gcloud compute tpus tpu-vm ssh my-tpu --worker=1
```

- `--zone`: Zone of the tpu to ssh. If not specified and the `compute/zone` property isn't…
- `--worker`: TPU worker to connect to. The supported value is a single 0-based index of the…

Flags: `--command`, `--dry-run`, `--force-key-file-overwrite`, `--internal-ip`, `--output-directory`, `--plain`, `--ssh-flag`, `--ssh-key-expiration`, `--ssh-key-expire-after`, `--ssh-key-file`, `--strict-host-key-checking`

### `start`  ⚠️ write

Start a Cloud TPU VM node.

```bash
gcloud compute tpus tpu-vm start TPU
gcloud compute tpus tpu-vm start my-tpu --zone=us-central1-b
```

- `--zone`: Zone of the Cloud TPU. If not specified, will use `default` compute/zone. To…

Flags: `--async`

### `stop`  ⚠️ write

Stop a Cloud TPU VM node.

```bash
gcloud compute tpus tpu-vm stop TPU
gcloud compute tpus tpu-vm stop my-tpu --zone=us-central1-b
```

- `--zone`: Zone of the Cloud TPU. If not specified, will use `default` compute/zone. To…

Flags: `--async`

### `update`  ⚠️ write

Update a Cloud TPU VM node.

```bash
gcloud compute tpus tpu-vm update TPU
gcloud compute tpus tpu-vm update my-tpu --description="A new description"
gcloud compute tpus tpu-vm update my-tpu --update-labels=k0=value0,k1=value1 --remove-labels=k2
```

- `--zone`: Zone of the Cloud TPU. If not specified, will use `default` compute/zone. To…
- `--description`: Text description of the TPU.
- `--update-labels`: Resource labels to update that represent user-provided metadata. If a label…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags: `--async`, `--attach-disk`, `--detach-disk`, `--internal-ips`, `--metadata-from-file` (+7 more: `--help`)

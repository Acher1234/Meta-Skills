# `gcloud compute tpus queued-resources`

List, create, delete, and manage Queued Resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Queued Resource.

```bash
gcloud compute tpus queued-resources create QUEUED_RESOURCE --runtime-version
gcloud compute tpus queued-resources create my-queued-resource --accelerator-type=v4-8 --runtime-version=v2-alpha-tpuv4 --node-id=my-node-001 --zone=us-central2-b --project=my-project
gcloud compute tpus queued-resources create my-queued-resource --accelerator-type=v4-8 --runtime-version=v2-alpha-tpuv4 --node-count=2 --zone=us-central2-b --project=my-project
```

- `--runtime-version`: Runtime version for the TPU, such as `tpu-ubuntu2204-base`.
- `--zone`: The compute/zone of the Cloud TPU. If not specified, will use `default`…
- `--accelerator-type`: Hardware configuration and topology type for the Tensor Processing Unit (TPU),…
- `--node-id`: Unqualified node identifier used to identify the node in the project once…
- `--node-count`: The number of nodes in a multislice provision, also used to generate the…

Flags: `--async`, `--boot-disk`, `--data-disk`, `--description`, `--guaranteed`, `--internal-ips`, `--labels`, `--metadata`, `--metadata-from-file`, `--network`, `--node-prefix`, `--range`, `--reservation-host-folder`, `--reservation-host-organization`, `--reservation-host-project`, `--reserved`, `--scopes`, `--service-account`, `--shielded-secure-boot`, `--spot` (+8 more: `--help`)

### `delete`  ⚠️ write

Delete a Queued Resource.

```bash
gcloud compute tpus queued-resources delete QUEUED_RESOURCE
gcloud compute tpus queued-resources delete my-queued-resource --zone=us-central1-b --project=my-project
```

- `--zone`: The compute/zone of the Cloud TPU. If not specified, will use `default`…

Flags: `--async`, `--force`

### `describe`

Describe a Queued Resource.

```bash
gcloud compute tpus queued-resources describe QUEUED_RESOURCE
gcloud compute tpus queued-resources describe my-queued-resource --zone=us-central1-b --project=my-project
```

- `--zone`: The compute/zone of the Cloud TPU. If not specified, will use `default`…

### `list`

List Queued Resources.

```bash
gcloud compute tpus queued-resources list
gcloud compute tpus queued-resources list --zone=us-central1-b --project=my-project
```

- `--zone`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `reset`  ⚠️ write

Reset a Queued Resource.

```bash
gcloud compute tpus queued-resources reset QUEUED_RESOURCE
gcloud compute tpus queued-resources reset --zone=us-central1-b --project=my-project
```

- `--zone`: The compute/zone of the Cloud TPU. If not specified, will use `default`…

Flags: `--async`

### `scp`  ⚠️ write

Copy files to and from a Cloud TPU Queued Resource via SCP.

```bash
gcloud compute tpus queued-resources scp [[USER@]INSTANCE:]SRC … [[USER@]INSTANCE:]DEST
gcloud compute tpus queued-resources scp ~/my-file my-qr:
gcloud compute tpus queued-resources scp ~/my-file my-qr: --worker=all --node=all
```

- `--zone`: Zone of the tpu to scp. If not specified and the `compute/zone` property isn't…
- `--worker`: TPU worker to connect to. The supported value is a single 0-based index of the…
- `--node`: TPU node(s) to connect to. The supported value is a single 0-based index of…

Flags: `--batch-size`, `--compress`, `--dry-run`, `--force-key-file-overwrite`, `--internal-ip`, `--plain`, `--recurse`, `--scp-flag`, `--ssh-key-expiration`, `--ssh-key-expire-after`, `--ssh-key-file`, `--strict-host-key-checking`, `--tunnel-through-iap`

### `ssh`  ⚠️ write

SSH into a Cloud TPU Queued Resource's node(s).

```bash
gcloud compute tpus queued-resources ssh [USER@]QR SSH_ARGS
gcloud compute tpus queued-resources ssh my-qr --command="last boot"
gcloud compute tpus queued-resources ssh my-qr --command="last boot" --worker=all --node=all
```

- `--zone`: Zone of the tpu to ssh. If not specified and the `compute/zone` property isn't…
- `--command`: Command to run on the Cloud TPU VM. Runs the command on the target Cloud TPU…
- `--worker`: TPU worker to connect to. The supported value is a single 0-based index of the…
- `--node`: TPU node(s) to connect to. The supported value is a single 0-based index of…

Flags: `--batch-size`, `--dry-run`, `--force-key-file-overwrite`, `--internal-ip`, `--output-directory`, `--plain`, `--ssh-flag`, `--ssh-key-expiration`, `--ssh-key-expire-after`, `--ssh-key-file`, `--strict-host-key-checking`, `--tunnel-through-iap`

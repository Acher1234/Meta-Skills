# `gcloud compute`

Create and manipulate Compute Engine resources. Back to [index](index.md).

### `config-ssh`  ⚠️ write

Populate SSH config files with Host entries from each instance.

```bash
gcloud compute config-ssh
```

Flags: `--dry-run`, `--force-key-file-overwrite`, `--remove`, `--ssh-config-file`, `--ssh-key-file`

### `connect-to-serial-port`  ⚠️ write

Connect to the serial port of an instance.

```bash
gcloud compute connect-to-serial-port [USER@]INSTANCE
```

- `--location`: If provided, the region in which the serial console connection will occur.…
- `--zone`: Zone of the instance to connect to. If not specified and the `compute/zone`…

Flags: `--dry-run`, `--extra-args`, `--force-key-file-overwrite`, `--port`, `--ssh-key-expiration`, `--ssh-key-expire-after`, `--ssh-key-file`

### `copy-files`  ⚠️ write

Copy files to and from Google Compute Engine virtual machines via scp.

```bash
gcloud compute copy-files [[USER@]INSTANCE:]SRC … [[USER@]INSTANCE:]DEST
gcloud compute copy-files example-instance:~/REMOTE-DIR ~/LOCAL-DIR --zone=us-central1-a
gcloud compute copy-files ~/LOCAL-FILE-1 ~/LOCAL-FILE-2 example-instance:~/REMOTE-DIR --zone=us-central1-a
```

- `--zone`: The zone of the instance to copy files to/from. If not specified and the…

Flags: `--dry-run`, `--force-key-file-overwrite`, `--plain`, `--ssh-key-expiration`, `--ssh-key-expire-after`, `--ssh-key-file`, `--strict-host-key-checking`

### `reset-windows-password`  ⚠️ write

Reset and return a password for a Windows machine instance.

```bash
gcloud compute reset-windows-password INSTANCE_NAME
```

- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…

Flags: `--user`

### `scp`  ⚠️ write

Copy files to and from Google Compute Engine virtual machines via scp.

```bash
gcloud compute scp [[USER@]INSTANCE:]SRC … [[USER@]INSTANCE:]DEST
gcloud compute scp --recurse example-instance:~/narnia ~/wardrobe
gcloud compute scp ~/localtest.txt ~/localtest2.txt example-instance:~/narnia
```

- `--region`: Configures the region to use when connecting via IP address or FQDN.
- `--zone`: The zone of the instance to copy files to/from. If not specified and the…
- `--recurse`: If set, copies directories and their nested contents recursively. This flag is…

Flags: `--compress`, `--dest-group`, `--dry-run`, `--force-key-file-overwrite`, `--internal-ip`, `--network`, `--plain`, `--port`, `--scp-flag`, `--ssh-key-expiration`, `--ssh-key-expire-after`, `--ssh-key-file`, `--strict-host-key-checking`, `--tunnel-through-iap`

### `sign-url`  ⚠️ write

Sign specified URL for use with Cloud CDN Signed URLs.

```bash
gcloud compute sign-url URL --expires-in --key-file --key-name
gcloud compute sign-url https://example.com/files/report.pdf --key-name=my-cdn-key --key-file=/path/to/cdn.key --expires-in=1h
```

- `--key-name`: Name of the Cloud CDN Signed URL key.
- `--key-file`: The file containing the RFC 4648 Section 5 base64url encoded 128-bit secret…
- `--expires-in`: The duration for which the signed URL will be valid. For example, specifying…

Flags: `--validate`

### `ssh`  ⚠️ write

SSH into a virtual machine instance.

```bash
gcloud compute ssh [USER@]INSTANCE SSH_ARGS
gcloud compute ssh example-instance --zone=us-central1-a
gcloud compute ssh example-instance --zone=us-central1-a --command="ps -ejH"
```

- `--region`: Configures the region to use when connecting via IP address or FQDN.
- `--zone`: Zone of the instance to connect to. If not specified and the `compute/zone`…
- `--command`: A command to run on the virtual machine. Runs the command on the target…

Flags: `--container`, `--dest-group`, `--dry-run`, `--force-key-file-overwrite`, `--internal-ip`, `--network`, `--plain`, `--ssh-flag`, `--ssh-key-expiration`, `--ssh-key-expire-after`, `--ssh-key-file`, `--strict-host-key-checking`, `--troubleshoot`, `--tunnel-through-iap`

### `start-iap-tunnel`  ⚠️ write

Starts an IAP TCP forwarding tunnel.

```bash
gcloud compute start-iap-tunnel INSTANCE_NAME INSTANCE_PORT
gcloud compute start-iap-tunnel my-instance 3389
gcloud compute start-iap-tunnel my-instance 3389 --local-host-port=localhost:3333
```

- `--region`: Configures the region to use when connecting via IP address or FQDN.
- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…
- `--local-host-port`: `LOCAL_HOST:LOCAL_PORT` on which gcloud should bind and listen for connections…

Flags: `--dest-group`, `--iap-tunnel-disable-connection-check`, `--network`

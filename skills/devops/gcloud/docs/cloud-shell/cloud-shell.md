# `gcloud cloud-shell`

Manage Google Cloud Shell. Back to [index](index.md).

### `get-mount-command`

*(DEPRECATED)* Prints a command to mount the Cloud Shell home directory via sshfs.

```bash
gcloud cloud-shell get-mount-command MOUNT_DIR
gcloud cloud-shell get-mount-command REMOTE-DIR
```

Flags: `--force-key-file-overwrite`, `--ssh-key-file`

### `scp`  ⚠️ write

Copies files between Cloud Shell and the local machine.

```bash
gcloud cloud-shell scp (cloudshell|localhost):SRC … (cloudshell|localhost):DEST
gcloud cloud-shell scp cloudshell:~/REMOTE-DIR localhost:~/LOCAL-DIR
gcloud cloud-shell scp localhost:~/LOCAL-FILE-1 localhost:~/LOCAL-FILE-2 cloudshell:~/REMOTE-DIR
```

Flags: `--dry-run`, `--force-key-file-overwrite`, `--recurse`, `--scp-flag`, `--ssh-key-file`

### `ssh`  ⚠️ write

Allows you to establish an interactive SSH session with Cloud Shell.

```bash
gcloud cloud-shell ssh
gcloud cloud-shell ssh
gcloud cloud-shell ssh --command=ls
```

- `--command`: A command to run in Cloud Shell. Runs the command in Cloud Shell and then exits.

Flags: `--authorize-session`, `--dry-run`, `--force-key-file-overwrite`, `--ssh-flag`, `--ssh-key-file`

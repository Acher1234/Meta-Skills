# `gcloud compute os-login ssh-keys`

List, add, update, and remove OS Login SSH Keys. Back to [index](index.md).

### `add`  ⚠️ write

Add an SSH public key to an OS Login profile.

```bash
gcloud compute os-login ssh-keys add (--key \| --key-file)
gcloud compute os-login ssh-keys add --key-file=/home/user/.ssh/id_rsa.pub
gcloud compute os-login ssh-keys add --key-file=/home/user/.ssh/id_rsa.pub --ttl=1y
```

- `--key`: The SSH public key to add to the OS Login Profile.
- `--key-file`: The path to a file containing an SSH public key to add to the OS Login Profile.
- `--ttl`: The amount of time before the SSH key expires. For example, specifying `30m`…

### `describe`

Describe an SSH Public Key from an OS Login Profile.

```bash
gcloud compute os-login ssh-keys describe (--key \| --key-file)
gcloud compute os-login ssh-keys describe --key-file=/home/user/.ssh/id_rsa.pub
gcloud compute os-login ssh-keys describe --key='KEY_FINGERPRINT'
```

- `--key`: The SSH public key to describe from the OS Login Profile. Key value can either…
- `--key-file`: The path to a file containing an SSH public key to describe from the OS Login…

### `list`

List SSH public keys from an OS Login profile.

```bash
gcloud compute os-login ssh-keys list
gcloud compute os-login ssh-keys list
gcloud compute os-login ssh-keys list --format=yaml
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove`  ⚠️ write

Remove an SSH public key from an OS Login profile.

```bash
gcloud compute os-login ssh-keys remove (--key \| --key-file)
gcloud compute os-login ssh-keys remove --key-file=/home/user/.ssh/id_rsa.pub
gcloud compute os-login ssh-keys remove --key='KEY_FINGERPRINT'
```

- `--key`: The SSH public key to remove from the OS Login Profile. Key value can either…
- `--key-file`: The path to a file containing an SSH public key to remove from the OS Login…

### `update`  ⚠️ write

Update an SSH public key in an OS Login profile.

```bash
gcloud compute os-login ssh-keys update (--key \| --key-file) --ttl
gcloud compute os-login ssh-keys update --ttl=7d --key-file=/home/user/.ssh/id_rsa.pub
gcloud compute os-login ssh-keys update --ttl=5y --key='KEY_FINGERPRINT'
```

- `--ttl`: The amount of time before the SSH key expires. For example, specifying `30m`…
- `--key`: The SSH public key to update the OS Login Profile. Key value can either be the…
- `--key-file`: The path to a file containing an SSH public key to update the OS Login…

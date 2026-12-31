# `gcloud bms ssh-keys`

Manage SSH keys for Bare Metal Solution. Back to [index](index.md).

### `add`  ⚠️ write

Add a public SSH key to the project in Bare Metal Solution.

```bash
gcloud bms ssh-keys add SSH_KEY (--key \| --key-file)
gcloud bms ssh-keys add my-ssh-key --project=my-project --key=ABC6695
gcloud bms ssh-keys add my-ssh-key --project=my-project --key-file=/home/user/.ssh/id_rsa.pub
```

- `--key`: The SSH public key to add
- `--key-file`: The path to a file containing an SSH public key to add

### `list`

List the SSH keys added to the project in Bare Metal Solution.

```bash
gcloud bms ssh-keys list
gcloud bms ssh-keys list
```

Flags: `--filter`, `--limit`

### `remove`  ⚠️ write

Remove an SSH key in Bare Metal Solution given its name.

```bash
gcloud bms ssh-keys remove SSH_KEY
gcloud bms ssh-keys remove my-ssh-key
```

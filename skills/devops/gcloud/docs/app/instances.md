# `gcloud app instances`

View and manage your App Engine instances. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a specified instance.

```bash
gcloud app instances delete INSTANCE --service --version
gcloud app instances delete i1 --service=s1 --version=v1
```

- `--service`: The service ID.
- `--version`: The version ID.

### `describe`

Display all data about an existing instance.

```bash
gcloud app instances describe INSTANCE --service --version
gcloud app instances describe --service=s1 --version=v1 i1
```

- `--service`: The service ID.
- `--version`: The version ID.

### `disable-debug`  ⚠️ write

Disable debug mode for an instance.

```bash
gcloud app instances disable-debug [INSTANCE]
gcloud app instances disable-debug --service=s1 --version=v1 i1
gcloud app instances disable-debug
```

- `--service`: If specified, only match instances belonging to the given service. This…
- `--version`: If specified, only match instances belonging to the given version. This…

### `enable-debug`  ⚠️ write

Enable debug mode for an instance (only works on the flexible environment).

```bash
gcloud app instances enable-debug [INSTANCE]
gcloud app instances enable-debug --service=s1 --version=v1 i1
gcloud app instances enable-debug
```

- `--service`: If specified, only match instances belonging to the given service. This…
- `--version`: If specified, only match instances belonging to the given version. This…

### `list`

List the instances affiliated with the current App Engine project.

```bash
gcloud app instances list
gcloud app instances list
gcloud app instances list -s myservice
```

Flags: `--filter`, `--limit`, `--page-size`, `--service`, `--sort-by`, `--uri`, `--version`

### `scp`  ⚠️ write

SCP from or to the VM of an App Engine Flexible instance.

```bash
gcloud app instances scp [INSTANCE:]SRC … [INSTANCE:]DEST
gcloud app instances scp --service=s1 --version=v1 i1:remote_file local_file
gcloud app instances scp --service=s1 --version=v1 local_1 local_1 i1:remote_dir
```

- `--service`: The service ID.
- `--version`: The version ID.

Flags: `--compress`, `--recurse`, `--tunnel-through-iap`

### `ssh`  ⚠️ write

SSH into the VM of an App Engine Flexible instance.

```bash
gcloud app instances ssh INSTANCE COMMAND
gcloud app instances ssh --service=s1 --version=v1 i1
gcloud app instances ssh --service=s1 --version=v1 i1 --container=gaeapp
```

- `--service`: The service ID.
- `--version`: The version ID.
- `--container`: Name of the container within the VM to connect to.

Flags: `--tunnel-through-iap`

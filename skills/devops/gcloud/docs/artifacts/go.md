# `gcloud artifacts go`

Manage Artifact Registry Go modules. Back to [index](index.md).

### `auth`  ⚠️ write

Print authentication commands for the GOAUTH environment variable.

```bash
gcloud artifacts go auth [URL …] --location
```

- `--location`: The location of the repository to print commands for.

Flags: `--json-key`

### `upload`  ⚠️ write

Upload a Go module to an artifact repository.

```bash
gcloud artifacts go upload --module-path --version
gcloud artifacts go upload --location=us-central1 --project=myproject --repository=myrepo           --module-path=the/module/path --version=v0.1.0 --source=/path/to/code
```

- `--module-path`: The module path of the Go module.
- `--version`: The version of the Go module.
- `--location`: Location of the repository. To set the `location` attribute: * provide the…
- `--repository`: ID of the repository or fully qualified identifier for the repository. To set…
- `--source`: The root directory of the go module source code, defaults to the current…

Flags: `--async`

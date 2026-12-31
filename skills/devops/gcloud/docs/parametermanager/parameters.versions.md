# `gcloud parametermanager parameters versions`

Manage Parameter Manager parameter version resources. Back to [index](index.md).

### `create`  ⚠️ write

Creates an Parameter Manager parameter version.

```bash
gcloud parametermanager parameters versions create PARAMETER_VERSION (--payload-data \| --payload-data-from-file)
gcloud parametermanager parameters versions create my-parameter-version --parameter=my-parameter --location=global
```

- `--payload-data`: bytes data for storing payload.
- `--payload-data-from-file`: bytes data for storing payload. Use a full or relative path to a local file…
- `--location`: The location id of the parameterVersion resource. To set the `location`…
- `--parameter`: The parameter id of the parameterVersion resource. To set the `parameter`…

Flags: `--disabled`, `--request-id`

### `delete`  ⚠️ write

Deletes a single Parameter Manager parameter version.

```bash
gcloud parametermanager parameters versions delete PARAMETER_VERSION
gcloud parametermanager parameters versions delete my-parameter-version --parameter=my-parameter --location=global
```

- `--location`: The location id of the parameterVersion resource. To set the `location`…
- `--parameter`: The parameter id of the parameterVersion resource. To set the `parameter`…

Flags: `--request-id`

### `describe`

Gets a single Parameter Manager parameter version.

```bash
gcloud parametermanager parameters versions describe PARAMETER_VERSION
gcloud parametermanager parameters versions describe my-parameter-version --parameter=my-parameter --location=global
```

- `--location`: The location id of the parameterVersion resource. To set the `location`…
- `--parameter`: The parameter id of the parameterVersion resource. To set the `parameter`…

Flags: `--view`

### `list`

List Parameter Manager parameter versions.

```bash
gcloud parametermanager parameters versions list --parameter
gcloud parametermanager parameters versions list --parameter=my-parameter --location=global
```

- `--parameter`: ID of the parameter or fully qualified identifier for the parameter. To set…
- `--location`: The location id of the parameter resource. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `render`  ⚠️ write

Gets a single Parameter Manager parameter version render.

```bash
gcloud parametermanager parameters versions render PARAMETER_VERSION
gcloud parametermanager parameters versions render my-parameter-version --parameter=my-parameter --location=global
```

- `--location`: The location id of the parameterVersion resource. To set the `location`…
- `--parameter`: The parameter id of the parameterVersion resource. To set the `parameter`…

### `update`  ⚠️ write

Updates the properties of a single Parameter Manager parameter version.

```bash
gcloud parametermanager parameters versions update PARAMETER_VERSION
gcloud parametermanager parameters versions update my-parameter-version --parameter=my-parameter --location=global
```

- `--location`: The location id of the parameterVersion resource. To set the `location`…
- `--parameter`: The parameter id of the parameterVersion resource. To set the `parameter`…

Flags: `--disabled`, `--request-id`

# `gcloud colab runtimes`

Manage Colab Enterprise runtimes. Back to [index](index.md).

### `create`  ⚠️ write

Create a notebook runtime.

```bash
gcloud colab runtimes create --display-name --runtime-template
gcloud colab runtimes create --region=us-central1 --display-name=my-runtime --runtime-template=my-template
gcloud colab runtimes create --runtime-user=USER@DOMAIN.COM --region=us-central1 --display-name=my-runtime --runtime-template=my-template
```

- `--display-name`: The display name of the runtime to create.
- `--runtime-template`: ID of the runtime template or fully qualified identifier for the runtime…
- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--runtime-user`: User email for the runtime owner. Runtimes can only be used by the owner. If a…

Flags: `--async`, `--description`, `--labels`, `--runtime-id`

### `delete`  ⚠️ write

Delete a runtime.

```bash
gcloud colab runtimes delete RUNTIME
gcloud colab runtimes delete my-runtime --region=us-central1
```

- `--region`: Cloud region for the runtime. To set the `region` attribute: * provide the…

Flags: `--async`

### `describe`

Describe a runtime.

```bash
gcloud colab runtimes describe RUNTIME
gcloud colab runtimes describe my-runtime --region=us-central1
```

- `--region`: Cloud region for the runtime. To set the `region` attribute: * provide the…

### `list`

List your project's runtimes.

```bash
gcloud colab runtimes list
gcloud colab runtimes list --region=us-central1
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `start`  ⚠️ write

Start a stopped runtime.

```bash
gcloud colab runtimes start RUNTIME
gcloud colab runtimes start my-runtime --region=us-central1
```

- `--region`: Cloud region for the runtime. To set the `region` attribute: * provide the…

Flags: `--async`

### `stop`  ⚠️ write

Stop a runtime.

```bash
gcloud colab runtimes stop RUNTIME
gcloud colab runtimes stop my-runtime --region=us-central1
```

- `--region`: Cloud region for the runtime. To set the `region` attribute: * provide the…

Flags: `--async`

### `upgrade`  ⚠️ write

Upgrade a runtime.

```bash
gcloud colab runtimes upgrade RUNTIME
gcloud colab runtimes upgrade my-runtime --region=us-central1
```

- `--region`: Cloud region for the runtime. To set the `region` attribute: * provide the…

Flags: `--async`

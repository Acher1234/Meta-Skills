# `gcloud app versions`

View and manage your App Engine versions. Back to [index](index.md).

### `browse`

Open the specified versions in a browser.

```bash
gcloud app versions browse VERSIONS …
gcloud app versions browse v1
gcloud app versions browse v1 --service="myService"
```

- `--service`: If specified, only open versions from the given service. If not specified, use…

Flags: `--launch-browser`

### `delete`  ⚠️ write

Delete a specified version.

```bash
gcloud app versions delete VERSIONS …
gcloud app versions delete --service=myService v1
gcloud app versions delete v1
```

- `--service`: If specified, only delete versions from the given service.

### `describe`

Display all data about an existing version.

```bash
gcloud app versions describe VERSION --service
```

- `--service`: The service corresponding to the version to show.

### `list`

List your existing versions.

```bash
gcloud app versions list
gcloud app versions list
gcloud app versions list --service=service1
```

- `--service`: Only show versions from this service.

Flags: `--filter`, `--hide-no-traffic`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `migrate`  ⚠️ write

Migrate traffic from one version to another for a set of services.

```bash
gcloud app versions migrate VERSION
gcloud app versions migrate v2
gcloud app versions migrate v2 --service="s1"
```

- `--service`: If specified, only migrate versions from the given service.

### `start`  ⚠️ write

Start serving specified versions.

```bash
gcloud app versions start VERSIONS …
gcloud app versions start v1
gcloud app versions start v1 v2
```

Flags: `--service`

### `stop`  ⚠️ write

Stop serving specified versions.

```bash
gcloud app versions stop VERSIONS …
gcloud app versions stop v1
gcloud app versions stop v1 v2
```

Flags: `--service`

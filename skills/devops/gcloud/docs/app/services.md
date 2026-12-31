# `gcloud app services`

View and manage your App Engine services. Back to [index](index.md).

### `browse`

Open the specified service(s) in a browser.

```bash
gcloud app services browse SERVICES …
gcloud app services browse default
gcloud app services browse myService --version="v1"
```

- `--version`: If specified, open services with a given version. If not specified, use a…

Flags: `--launch-browser`

### `delete`  ⚠️ write

Delete services in the current project.

```bash
gcloud app services delete SERVICES …
gcloud app services delete service1
gcloud app services delete service1 service2
```

Flags: `--version`

### `describe`

Display all data about an existing service.

```bash
gcloud app services describe SERVICE
gcloud app services describe s1
```

### `list`

List your existing services.

```bash
gcloud app services list
gcloud app services list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `set-traffic`  ⚠️ write

Set traffic splitting settings.

```bash
gcloud app services set-traffic [SERVICES …] --splits
gcloud app services set-traffic s1 --splits=v2=1
gcloud app services set-traffic s1 --splits=v2=.5,v1=.5
```

- `--splits`: Key-value pairs describing what proportion of traffic should go to each…

Flags: `--migrate`, `--split-by`

### `update`  ⚠️ write

Update service-level settings.

```bash
gcloud app services update [SERVICES …] --ingress
gcloud app services update default --ingress=internal-only
```

- `--ingress`: Control what traffic can reach the app. _INGRESS_ must be one of: *all*,…

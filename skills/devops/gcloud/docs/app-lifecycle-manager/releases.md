# `gcloud app-lifecycle-manager releases`

Manage App Lifecycle Manager releases. Back to [index](index.md).

### `create`  ⚠️ write

Create a release.

```bash
gcloud app-lifecycle-manager releases create RELEASE --blueprint-package --unit-kind
gcloud app-lifecycle-manager releases create my-release --location=us-central1 --unit-kind=my-unit-kind --blueprint-package=us-central1-docker.pkg.dev/my-project/my-repo/my-blueprint:v2
gcloud app-lifecycle-manager releases create my-release --location=us-central1 --unit-kind=my-unit-kind --blueprint-package=us-central1-docker.pkg.dev/my-project/my-repo/my-blueprint:v2 --upgradeable-from-releases=my-old-release --input-variable-defaults=variable=instance_name,value=my-instance,type=string --labels=env=prod
```

- `--unit-kind`: ID of the unitKind or fully qualified identifier for the unitKind. To set the…
- `--blueprint-package`: URI of the blueprint used by the unit. The blueprint package cannot be changed…
- `--location`: For resources [release, unit-kind], provides fallback value for resource…
- `--upgradeable-from-releases`: Releases from which a unit can be upgraded to this release. If empty, no…
- `--input-variable-defaults`: Mapping of input variables to default values. A maximum of 100 input variables…

Flags: `--labels`

### `delete`  ⚠️ write

Delete a release.

```bash
gcloud app-lifecycle-manager releases delete RELEASE
gcloud app-lifecycle-manager releases delete my-release --location=us-central1
gcloud app-lifecycle-manager releases delete my-release --location=us-central1 --quiet
```

- `--location`: Location ID To set the `location` attribute: * provide the argument `release`…

### `describe`

Describe a release.

```bash
gcloud app-lifecycle-manager releases describe RELEASE
gcloud app-lifecycle-manager releases describe my-release --location=us-central1
gcloud app-lifecycle-manager releases describe my-release --location=us-central1 --format="yaml(unitKind,blueprint)"
```

- `--location`: Location ID To set the `location` attribute: * provide the argument `release`…

### `list`

List releases.

```bash
gcloud app-lifecycle-manager releases list
gcloud app-lifecycle-manager releases list --location=us-central1
gcloud app-lifecycle-manager releases list --filter="labels.env=prod" --format="value(name)"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a release.

```bash
gcloud app-lifecycle-manager releases update RELEASE
gcloud app-lifecycle-manager releases update my-release --location=us-central1 --update-labels=env=prod
gcloud app-lifecycle-manager releases update my-release --location=us-central1 --add-upgradeable-from-releases=my-old-release --add-input-variable-defaults=variable=instance_name,value=my-instance,type=string
```

- `--location`: Location ID To set the `location` attribute: * provide the argument `release`…
- `--update-labels`: Update labels value or add key value pair. Labels on the resource, which can…
- `--add-upgradeable-from-releases`: Add new value to upgradeable_from_releases list.
- `--add-input-variable-defaults`: Add new value to input_variable_defaults list. Mapping of input variables to…

Flags: `--input-variable-defaults`, `--labels`, `--upgradeable-from-releases` (+6 more: `--help`)

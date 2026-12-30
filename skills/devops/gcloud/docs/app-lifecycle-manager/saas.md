# `gcloud app-lifecycle-manager saas`

Manage App Lifecycle Manager SaaS offerings. Back to [index](index.md).

### `create`  ⚠️ write

Create a SaaS offering.

```bash
gcloud app-lifecycle-manager saas create SAAS --locations
gcloud app-lifecycle-manager saas create my-saas --location=us-central1 --locations=name=us-central1
gcloud app-lifecycle-manager saas create my-saas --location=us-central1 --locations=name=us-central1 --locations=name=europe-west1 --labels=env=prod
```

- `--locations`: Required, Locations in which the SaaS offering is available. Rollouts use this…
- `--location`: Location ID To set the `location` attribute: * provide the argument `saas` on…
- `--labels`: Labels on the resource, which can be used for categorization, similar to…

Flags: `--application-template`, `--application-template-revision`

### `delete`  ⚠️ write

Delete a SaaS offering.

```bash
gcloud app-lifecycle-manager saas delete SAAS
gcloud app-lifecycle-manager saas delete my-saas --location=us-central1
gcloud app-lifecycle-manager saas delete my-saas --location=us-central1 --quiet
```

- `--location`: Location ID To set the `location` attribute: * provide the argument `saas` on…

### `describe`

Describe a SaaS offering.

```bash
gcloud app-lifecycle-manager saas describe SAAS
gcloud app-lifecycle-manager saas describe my-saas --location=us-central1
gcloud app-lifecycle-manager saas describe my-saas --location=us-central1 --format="yaml(name,labels,updateTime)"
```

- `--location`: Location ID To set the `location` attribute: * provide the argument `saas` on…

### `list`

List SaaS offerings.

```bash
gcloud app-lifecycle-manager saas list
gcloud app-lifecycle-manager saas list --location=us-central1
gcloud app-lifecycle-manager saas list --filter="labels.env=prod" --format="value(name)"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a SaaS offering.

```bash
gcloud app-lifecycle-manager saas update SAAS
gcloud app-lifecycle-manager saas update my-saas --location=us-central1 --update-labels=env=prod
gcloud app-lifecycle-manager saas update my-saas --location=us-central1 --add-locations=name=europe-west1 --remove-labels=env
```

- `--location`: Location ID To set the `location` attribute: * provide the argument `saas` on…
- `--update-labels`: Update labels value or add key value pair. Labels on the resource, which can…
- `--add-locations`: Add new value to locations list. Locations in which the SaaS offering is…
- `--remove-labels`: Remove existing value from map labels. Sets `remove_labels` value. :::…

Flags: `--application-template`, `--application-template-revision`, `--labels`, `--locations` (+4 more: `--help`)

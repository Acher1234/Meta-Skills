# `gcloud vector-search collections indexes`

Manage Index resources. Back to [index](index.md).

### `create`  ⚠️ write

Create an index.

```bash
gcloud vector-search collections indexes create INDEX --index-field
gcloud vector-search collections indexes create my-index --collection=my-collection --location=us-central1 --index-field='my-embedding-field' --display-name='My Index' --project=my-project
gcloud vector-search collections indexes create my-index-2 --collection=my-collection --location=us-central1 --index-field='my-embedding-field' --display-name='My Index 2' --filter-fields=genre,year --store-fields=title --project=my-project
```

- `--index-field`: The collection schema field to index.
- `--location`: The location id of the index resource. To set the `location` attribute: *…
- `--collection`: The collection id of the index resource. To set the `collection` attribute: *…
- `--display-name`: User-specified display name of the index
- `--filter-fields`: The fields to push into the index to enable fast ANN inline filtering.

Flags: `--async`, `--dedicated-infrastructure-autoscaling-spec-max-replica-count`, `--dedicated-infrastructure-autoscaling-spec-min-replica-count`, `--dedicated-infrastructure-mode`, `--dense-scann-feature-norm-type`, `--description`, `--distance-metric`, `--labels`, `--request-id`, `--store-fields`

### `delete`  ⚠️ write

Delete an index.

```bash
gcloud vector-search collections indexes delete INDEX
gcloud vector-search collections indexes delete my-index --collection=my-collection --location=us-central1 --project=my-project
```

- `--location`: The location id of the index resource. To set the `location` attribute: *…
- `--collection`: The collection id of the index resource. To set the `collection` attribute: *…

Flags: `--async`, `--request-id`

### `describe`

Describe an index.

```bash
gcloud vector-search collections indexes describe INDEX
gcloud vector-search collections indexes describe my-index --collection=my-collection --location=us-central1 --project=my-project
```

- `--location`: The location id of the index resource. To set the `location` attribute: *…
- `--collection`: The collection id of the index resource. To set the `collection` attribute: *…

### `list`

List indexes.

```bash
gcloud vector-search collections indexes list --collection
gcloud vector-search collections indexes list --collection=my-collection --location=us-central1 --project=my-project
```

- `--collection`: ID of the collection or fully qualified identifier for the collection. To set…
- `--location`: The location id of the collection resource. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an index.

```bash
gcloud vector-search collections indexes update INDEX
gcloud vector-search collections indexes update my-index --collection=my-collection --location=us-central1 --display-name='My Updated Index' --description='My updated index description' --project=my-project
```

- `--location`: The location id of the index resource. To set the `location` attribute: *…
- `--collection`: The collection id of the index resource. To set the `collection` attribute: *…
- `--display-name`: User-specified display name of the index
- `--description`: User-specified description of the index

Flags: `--async`, `--dedicated-infrastructure-autoscaling-spec-max-replica-count`, `--dedicated-infrastructure-autoscaling-spec-min-replica-count`, `--dedicated-infrastructure-mode`, `--dense-scann-feature-norm-type`, `--distance-metric`, `--filter-fields`, `--index-field`, `--labels`, `--request-id`, `--store-fields` (+11 more: `--help`)

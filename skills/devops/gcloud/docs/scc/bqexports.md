# `gcloud scc bqexports`

Manage Cloud SCC (Security Command Center) BigQuery exports. Back to [index](index.md).

### `create`  ⚠️ write

Create a Security Command Center BigQuery export.

```bash
gcloud scc bqexports create BIG_QUERY_EXPORT --dataset
gcloud scc bqexports create test-bq-export           --organization=123           --dataset=projects/234/datasets/abc           --description="This is a test BigQuery export"           --filter="category=\"XSS_SCRIPTING\""
gcloud scc bqexports create test-bq-export --folder=456           --dataset=projects/234/datasets/abc           --description="This is a test BigQuery export"           --filter="category=\"XSS_SCRIPTING\""
```

- `--dataset`: The dataset to write findings updates to.
- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--organization`: Organization where the BigQuery export resides. Formatted as organizations/123…
- `--description`: The text that will be used to describe a BigQuery export.
- `--filter`: The filter string which will applied to findings muted by a BigQuery export.

Flags: `--deletion-notifications-enabled`, `--folder`, `--project`

### `delete`  ⚠️ write

Delete a Security Command Center BigQuery export.

```bash
gcloud scc bqexports delete BIG_QUERY_EXPORT
gcloud scc bqexports delete test-bq-export           --organization=123
gcloud scc bqexports delete test-bq-export --folder=456
```

- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--organization`: Organization where the BigQuery export resides. Formatted as organizations/123…
- `--folder`: Folder where the BigQuery export resides. Formatted as folders/456 or just 456.

Flags: `--project`

### `get`

Get a Security Command Center BigQuery export.

```bash
gcloud scc bqexports get BIG_QUERY_EXPORT
gcloud scc bqexports get test-bq-export             --organization=123
gcloud scc bqexports get test-bq-export --folder=456
```

- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--organization`: Organization where the BigQuery export resides. Formatted as organizations/123…
- `--folder`: Folder where the BigQuery export resides. Formatted as folders/456 or just 456.

Flags: `--project`

### `list`

List Security Command Center BigQuery exports.

```bash
gcloud scc bqexports list (--folder \| --organization \| --project)
gcloud scc bqexports list --organization=123
gcloud scc bqexports list --folder=456
```

- `--project`: Project (id or number) where the BigQuery export resides. Formatted as…
- `--organization`: Organization where the BigQuery export resides. Formatted as organizations/123…
- `--folder`: Folder where the BigQuery export resides. Formatted as folders/456 or just 456.
- `--location`: When data residency controls are enabled, this attribute specifies the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update a Security Command Center BigQuery export.

```bash
gcloud scc bqexports update BIG_QUERY_EXPORT
gcloud scc bqexports update test-bq-export           --organization=123           --dataset=projects/234/datasets/abc           --description="This is a test BigQuery export"           --filter="category=\"XSS_SCRIPTING\""
gcloud scc bqexports update test-bq-export --folder=456           --dataset=projects/234/datasets/abc           --description="This is a test BigQuery export"           --filter="category=\"XSS_SCRIPTING\""
```

- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--organization`: Organization where the BigQuery export resides. Formatted as organizations/123…
- `--dataset`: The dataset to write findings updates to.
- `--description`: The text that will be used to describe a BigQuery export.
- `--filter`: The filter string which will applied to findings muted by a BigQuery export.

Flags: `--deletion-notifications-enabled`, `--folder`, `--project` (+1 more: `--help`)

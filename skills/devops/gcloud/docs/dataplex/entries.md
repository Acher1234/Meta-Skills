# `gcloud dataplex entries`

Manage Dataplex Catalog Entries resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Dataplex Entry resource.

```bash
gcloud dataplex entries create ENTRY --entry-type
gcloud dataplex entries create my-dataplex-entry --location=us-central1 --entry_group=my-entry-group --entry-type projects/my-project/locations/us-central1/entryTypes/my-type
gcloud dataplex entries create my-child-entry --location=us-central1 --entry_group=my-entry-group --entry-type projects/my-project/locations/us-central1/entryTypes/my-type --parent-entry projects/my-project/locations/us-central1/entryGroups/my-entry-group/entries/my-parent-entry
```

- `--entry-type`: ID of the entry type or fully qualified identifier for the entry type. To set…
- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--parent-entry`: ID of the entry or fully qualified identifier for the entry. To set the…

Flags: `--aspects`, `--entry-group`, `--entry-source-ancestors`, `--entry-source-create-time`, `--entry-source-description`, `--entry-source-display-name`, `--entry-source-labels`, `--entry-source-platform`, `--entry-source-resource`, `--entry-source-system`, `--entry-source-update-time`, `--entry-type-location`, `--entry-type-project`, `--fully-qualified-name`

### `delete`  ⚠️ write

Delete a Dataplex entry.

```bash
gcloud dataplex entries delete ENTRY
gcloud dataplex entries delete entry1 --entry-group=entry-group1 --location=us-central1 --project=test-project
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--entry-group`: Entry group containing Dataplex Entries. To set the `entry-group` attribute: *…

### `describe`

Describe a Dataplex entry.

```bash
gcloud dataplex entries describe ENTRY
gcloud dataplex entries describe entry1 --entry-group=entry-group1 --location=us-central1 --project=test-project
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--entry-group`: Entry group containing Dataplex Entries. To set the `entry-group` attribute: *…

Flags: `--aspect-types`, `--paths`, `--view`

### `list`

List Dataplex entries.

```bash
gcloud dataplex entries list --entry-group
gcloud dataplex entries list --entry-group=entry-group1 --location=us-central1 --project=test-project
```

- `--entry-group`: ID of the entry group or fully qualified identifier for the entry group. To…
- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `lookup`

Lookup a Dataplex entry.

```bash
gcloud dataplex entries lookup ENTRY
gcloud dataplex entries lookup entry1 --entry-group=entry-group1 --location=us-central1 --project=test-project
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--entry-group`: Entry group containing Dataplex Entries. To set the `entry-group` attribute: *…

Flags: `--aspect-types`, `--paths`, `--view`

### `modify`  ⚠️ write

Modify a Dataplex Entry.

```bash
gcloud dataplex entries modify ENTRY
gcloud dataplex entries modify entry1 --project=test-project --location=us-central1 --entry-group entry-group1 --fully-qualified-name='custom:a.b.c'
gcloud dataplex entries modify entry1 --project=test-project --location=us-central1 --entry-group entry-group1 --entry-source-description='Updated description' --entry-source-update-time='1998-09-04T12:00:00-0700'
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--entry-group`: Entry group containing Dataplex Entries. To set the `entry-group` attribute: *…
- `--fully-qualified-name`: FQN, a name for the entry that can reference it in an external system.
- `--entry-source-description`: Description of the Entry.
- `--entry-source-update-time`: The update date and time of the resource in the source system.

Flags: `--entry-source-create-time`, `--entry-source-display-name`, `--entry-source-labels`, `--entry-source-platform`, `--entry-source-resource`, `--entry-source-system` (+10 more: `--help`)

### `remove-aspects`  ⚠️ write

Remove aspects from a Dataplex Entry.

```bash
gcloud dataplex entries remove-aspects ENTRY --keys
gcloud dataplex entries remove-aspects entry1 --project=test-project --location=us-central1 --entry-group entry-group1 --keys='test-project.us-central1.some-aspect-type@*'
gcloud dataplex entries remove-aspects entry1 --project=test-project --location=us-central1 --entry-group entry-group1 --keys='*@Schema.column1'
```

- `--keys`: List of Aspect keys, identifying Aspects to remove from the entry. Keys are in…
- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--entry-group`: Entry group containing Dataplex Entries. To set the `entry-group` attribute: *…

### `search`

Searches for Dataplex entries.

```bash
gcloud dataplex entries search QUERY --project
gcloud dataplex entries search 'foo' --project=my-project
```

- `--project`: The project to which the request should be attributed.

Flags: `--limit`, `--order-by`, `--page-size`, `--scope`, `--semantic-search`

### `update`  ⚠️ write

Update a Dataplex Entry.

```bash
gcloud dataplex entries update ENTRY
gcloud dataplex entries update entry1 --project=test-project --location=us-central1 --entry-group entry-group1 --fully-qualified-name='custom:a.b.c'
gcloud dataplex entries update entry1 --project=test-project --location=us-central1 --entry-group entry-group1 --entry-source-description='Updated description' --entry-source-update-time='1998-09-04T12:00:00-0700'
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--entry-group`: Entry group containing Dataplex Entries. To set the `entry-group` attribute: *…
- `--fully-qualified-name`: FQN, a name for the entry that can reference it in an external system.
- `--entry-source-description`: Description of the Entry.
- `--entry-source-update-time`: The update date and time of the resource in the source system.

Flags: `--entry-source-create-time`, `--entry-source-display-name`, `--entry-source-labels`, `--entry-source-platform`, `--entry-source-resource`, `--entry-source-system` (+10 more: `--help`)

### `update-aspects`  ⚠️ write

Add or update aspects for a Dataplex Entry.

```bash
gcloud dataplex entries update-aspects ENTRY --aspects
gcloud dataplex entries update-aspects entry1 --project=test-project --location=us-central1 --entry-group entry-group1 --aspects=path-to-a-file-with-aspects.json
```

- `--aspects`: Path to a YAML or JSON file containing Aspects to add or update. When this…
- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--entry-group`: Entry group containing Dataplex Entries. To set the `entry-group` attribute: *…

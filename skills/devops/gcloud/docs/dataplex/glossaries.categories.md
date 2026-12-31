# `gcloud dataplex glossaries categories`

Manage Dataplex glossary categories. Back to [index](index.md).

### `create`  ⚠️ write

Creates a glossary category.

```bash
gcloud dataplex glossaries categories create GLOSSARY_CATEGORY --parent
gcloud dataplex glossaries categories create test-category --glossary=test-glossary
```

- `--parent`: Immediate parent of the created glossary category.
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--glossary`: The name of glossary category to use. To set the `glossary` attribute: *…

Flags: `--description`, `--display-name`, `--labels`

### `delete`  ⚠️ write

Deletes a glossary category.

```bash
gcloud dataplex glossaries categories delete GLOSSARY_CATEGORY
gcloud dataplex glossaries categories delete test-category --glossary=test-glossary --location=us-central1 --project=test-project
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--glossary`: Identifier of the Dataplex Glossary resource. To set the `glossary` attribute:…

### `describe`

Describes a glossary category.

```bash
gcloud dataplex glossaries categories describe GLOSSARY_CATEGORY
gcloud dataplex glossaries categories describe test-category --glossary=test-glossary --location=us-central1 --project=test-project
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--glossary`: Identifier of the Dataplex Glossary resource. To set the `glossary` attribute:…

### `list`

List glossary categories.

```bash
gcloud dataplex glossaries categories list --glossary
gcloud dataplex glossaries categories list --glossary=test-glossary --location=us-central1 --project=test-project
```

- `--glossary`: ID of the glossary or fully qualified identifier for the glossary. To set the…
- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Updates a glossary category.

```bash
gcloud dataplex glossaries categories update GLOSSARY_CATEGORY
gcloud dataplex glossaries categories update test-category --location=us-central1 --project=test-project
gcloud dataplex glossaries categories update test-category --location=us-central1 --project=test-project
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

Flags: `--description`, `--display-name`, `--glossary`, `--labels`, `--parent`

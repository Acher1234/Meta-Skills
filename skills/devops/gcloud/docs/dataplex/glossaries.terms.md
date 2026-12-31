# `gcloud dataplex glossaries terms`

Manage Dataplex glossary terms. Back to [index](index.md).

### `create`  ⚠️ write

Creates a glossary term.

```bash
gcloud dataplex glossaries terms create GLOSSARY_TERM --parent
gcloud dataplex glossaries terms create test-term --glossary=test-glossary
```

- `--parent`: Immediate parent of the created glossary term.
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--glossary`: The name of glossary term to use. To set the `glossary` attribute: * provide…

Flags: `--description`, `--display-name`, `--labels`

### `delete`  ⚠️ write

Deletes a glossary term.

```bash
gcloud dataplex glossaries terms delete GLOSSARY_TERM
gcloud dataplex glossaries terms delete test-term --glossary=test-glossary --location=us-central1 --project=test-project
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--glossary`: Identifier of the Dataplex Glossary resource. To set the `glossary` attribute:…

### `describe`

Describes a glossary term.

```bash
gcloud dataplex glossaries terms describe GLOSSARY_TERM
gcloud dataplex glossaries terms describe test-term --glossary=test-glossary --location=us-central1 --project=test-project
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--glossary`: Identifier of the Dataplex Glossary resource. To set the `glossary` attribute:…

### `list`

List glossary terms.

```bash
gcloud dataplex glossaries terms list --glossary
gcloud dataplex glossaries terms list --glossary=test-glossary --location=us-central1 --project=test-project
```

- `--glossary`: ID of the glossary or fully qualified identifier for the glossary. To set the…
- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Updates a glossary term.

```bash
gcloud dataplex glossaries terms update GLOSSARY_TERM
gcloud dataplex glossaries terms update test-term --location=us-central1 --project=test-project
gcloud dataplex glossaries terms update test-term --location=us-central1 --project=test-project
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

Flags: `--description`, `--display-name`, `--glossary`, `--labels`, `--parent`

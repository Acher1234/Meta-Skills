# `gcloud ml language`

Use the Google Cloud Natural Language API to analyze text. Back to [index](index.md).

### `analyze-entities`

Use Google Cloud Natural Language API to identify entities in text.

```bash
gcloud ml language analyze-entities (--content \| --content-file)
gcloud ml language analyze-entities --content='puppies'
gcloud ml language analyze-entities --content-file='myfile.txt'
```

- `--content`: Specify input text on the command line. Useful for experiments, or for…
- `--content-file`: Specify a local file or Google Cloud Storage (format `gs://bucket/object`)…

Flags: `--content-type`, `--encoding-type`, `--language`

### `analyze-entity-sentiment`

Use Google Cloud Natural Language API to identify entity-level sentiment.

```bash
gcloud ml language analyze-entity-sentiment (--content \| --content-file)
gcloud ml language analyze-entity-sentiment --content='puppies'
gcloud ml language analyze-entity-sentiment --content-file='myfile.txt'
```

- `--content`: Specify input text on the command line. Useful for experiments, or for…
- `--content-file`: Specify a local file or Google Cloud Storage (format `gs://bucket/object`)…

Flags: `--content-type`, `--encoding-type`, `--language`

### `analyze-sentiment`

Use Google Cloud Natural Language API to identify sentiments in a text.

```bash
gcloud ml language analyze-sentiment (--content \| --content-file)
gcloud ml language analyze-sentiment --content='I love puppies.'
gcloud ml language analyze-sentiment --content-file='myfile.txt'
```

- `--content`: Specify input text on the command line. Useful for experiments, or for…
- `--content-file`: Specify a local file or Google Cloud Storage (format `gs://bucket/object`)…

Flags: `--content-type`, `--encoding-type`, `--language`

### `analyze-syntax`

Use Google Cloud Natural Language API to identify linguistic information.

```bash
gcloud ml language analyze-syntax (--content \| --content-file)
gcloud ml language analyze-syntax --content='They drink'
gcloud ml language analyze-syntax --content-file='myfile.txt'
```

- `--content`: Specify input text on the command line. Useful for experiments, or for…
- `--content-file`: Specify a local file or Google Cloud Storage (format `gs://bucket/object`)…

Flags: `--content-type`, `--encoding-type`, `--language`

### `classify-text`  ⚠️ write

Classifies input document into categories.

```bash
gcloud ml language classify-text (--content \| --content-file)
gcloud ml language classify-text --content='Long Political Text.'
gcloud ml language classify-text --content-file='myfile.txt'
```

- `--content`: Specify input text on the command line. Useful for experiments, or for…
- `--content-file`: Specify a local file or Google Cloud Storage (format `gs://bucket/object`)…

Flags: `--content-type`, `--language`

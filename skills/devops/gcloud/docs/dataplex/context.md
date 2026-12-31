# `gcloud dataplex context`

Manage Dataplex Context. Back to [index](index.md).

### `lookup`

Looks up metadata that can be used as context by agents.

```bash
gcloud dataplex context lookup --resources
gcloud dataplex context lookup --location=us-central1 --project=test-dataplex --resources=resource1,resource2
gcloud dataplex context lookup --location=us-central1 --project=test-dataplex --resources=projects/test-dataplex/locations/us-central1/entryGroups/my-group/entries/my-entry
```

- `--resources`: The identifier describing the resource, for example:…
- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--all-schema-fields`, `--context-format`, `--options`

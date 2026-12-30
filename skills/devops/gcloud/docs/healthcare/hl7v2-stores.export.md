# `gcloud healthcare hl7v2-stores export`

Manage Cloud Healthcare API HL7v2 store exports. Back to [index](index.md).

### `gcs`  ⚠️ write

Export Cloud Healthcare API HL7v2 messages to Google Cloud Storage.

```bash
gcloud healthcare hl7v2-stores export gcs HL7V2_STORE --gcs-uri
gcloud healthcare hl7v2-stores export gcs test-hl7v2-store --gcs-uri=gs://testGcsBucket/someFolder --dataset=test-dataset
gcloud healthcare hl7v2-stores export gcs test-hl7v2-store --gcs-uri=gs://testGcsBucket/someFolder --dataset=test-dataset --message-view=RAW_ONLY
```

- `--gcs-uri`: The Cloud Storage destination location. Specify a path to a Cloud Storage…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…
- `--message-view`: Specifies the parts of the Message resource to include in the export. The…

Flags: `--async`, `--end-time`, `--start-time`

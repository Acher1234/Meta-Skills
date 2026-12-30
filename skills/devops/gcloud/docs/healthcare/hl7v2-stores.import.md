# `gcloud healthcare hl7v2-stores import`

Manage Cloud Healthcare API HL7v2 store imports. Back to [index](index.md).

### `gcs`  ⚠️ write

Import HL7v2 messages from Google Cloud Storage into a Cloud Healthcare API HL7v2 store.

```bash
gcloud healthcare hl7v2-stores import gcs HL7V2_STORE --gcs-uri
gcloud healthcare hl7v2-stores import gcs test-hl7v2-store --gcs-uri=gs://testGcsBucket/someFolder --dataset=test-dataset
```

- `--gcs-uri`: Cloud Storage source data locations. Each Cloud Storage object should be a…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

Flags: `--async`

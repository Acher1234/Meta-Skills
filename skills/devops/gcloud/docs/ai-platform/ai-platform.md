# `gcloud ai-platform`

Manage AI Platform jobs and models. Back to [index](index.md).

### `predict`  ⚠️ write

Run AI Platform online prediction.

```bash
gcloud ai-platform predict (--json-instances \| --json-request \| --text-instances) --model
```

- `--json-instances`: Path to a local file from which instances are read. Instances are in JSON…
- `--json-request`: Path to a local file containing the body of JSON request. An example of a JSON…
- `--model`: Name of the model.
- `--text-instances`: Path to a local file from which instances are read. Instances are in UTF-8…
- `--region`: Google Cloud region of the regional endpoint to use for this command. For the…

Flags: `--signature-name`, `--version`

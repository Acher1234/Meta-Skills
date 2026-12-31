# `gcloud ai-platform local`

AI Platform Local commands. Back to [index](index.md).

### `predict`  ⚠️ write

Run prediction locally.

```bash
gcloud ai-platform local predict (--json-instances \| --json-request \| --text-instances) --model-dir
```

- `--json-instances`: Path to a local file from which instances are read. Instances are in JSON…
- `--json-request`: Path to a local file containing the body of JSON request. An example of a JSON…
- `--model-dir`: Path to the model.
- `--text-instances`: Path to a local file from which instances are read. Instances are in UTF-8…

Flags: `--framework`, `--signature-name`

### `train`  ⚠️ write

Run an AI Platform training job locally.

```bash
gcloud ai-platform local train USER_ARGS --module-name
```

- `--module-name`: Name of the module to run.

Flags: `--distributed`, `--evaluator-count`, `--job-dir`, `--package-path`, `--parameter-server-count`, `--start-port`, `--worker-count`

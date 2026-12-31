# `gcloud ml video`

Cloud ML Video-Intelligence command groups. Back to [index](index.md).

### `detect-explicit-content`  ⚠️ write

Detect explicit content in videos.

```bash
gcloud ml video detect-explicit-content INPUT_PATH
gcloud ml video detect-explicit-content gs://my_bucket/input_file.mp4
```

- `--region`: Optional Cloud region where annotation should take place. If no region is…

Flags: `--async`, `--output-uri`, `--segments`

### `detect-labels`  ⚠️ write

Detect general labels for videos.

```bash
gcloud ml video detect-labels INPUT_PATH
gcloud ml video detect-labels gs://my_bucket/input_file.mp4
```

- `--region`: Optional Cloud region where annotation should take place. If no region is…

Flags: `--async`, `--detection-mode`, `--output-uri`, `--segments`

### `detect-shot-changes`  ⚠️ write

Detect shot changes in videos.

```bash
gcloud ml video detect-shot-changes INPUT_PATH
gcloud ml video detect-shot-changes gs://my_bucket/input_file.mp4
```

- `--region`: Optional Cloud region where annotation should take place. If no region is…

Flags: `--async`, `--output-uri`, `--segments`

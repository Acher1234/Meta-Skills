# `gcloud ml vision`

Use Google Cloud Vision to analyze images. Back to [index](index.md).

### `detect-document`  ⚠️ write

Detect dense text in an image.

```bash
gcloud ml vision detect-document IMAGE_PATH
gcloud ml vision detect-document gs://my_bucket/input_file
```

Flags: `--language-hints`

### `detect-faces`  ⚠️ write

Detect faces within an image.

```bash
gcloud ml vision detect-faces IMAGE_PATH
gcloud ml vision detect-faces gs://my_bucket/input_file
```

Flags: `--max-results`

### `detect-image-properties`  ⚠️ write

Detect general attributes of an image.

```bash
gcloud ml vision detect-image-properties IMAGE_PATH
gcloud ml vision detect-image-properties gs://my_bucket/input_file
```

### `detect-labels`  ⚠️ write

Detect broad sets of categories within an image.

```bash
gcloud ml vision detect-labels IMAGE_PATH
gcloud ml vision detect-labels gs://my_bucket/input_file
```

Flags: `--max-results`

### `detect-landmarks`  ⚠️ write

Detect popular natural and man-made structures within an image.

```bash
gcloud ml vision detect-landmarks IMAGE_PATH
gcloud ml vision detect-landmarks gs://my_bucket/input_file
```

Flags: `--max-results`

### `detect-logos`  ⚠️ write

Detect popular product logos within an image.

```bash
gcloud ml vision detect-logos IMAGE_PATH
gcloud ml vision detect-logos gs://my_bucket/input_file
```

Flags: `--max-results`

### `detect-objects`  ⚠️ write

Detect and extract multiple objects in an image with object localization.

```bash
gcloud ml vision detect-objects IMAGE_PATH
gcloud ml vision detect-objects gs://my_bucket/input_file
```

### `detect-safe-search`  ⚠️ write

Detect explicit content in an image.

```bash
gcloud ml vision detect-safe-search IMAGE_PATH
gcloud ml vision detect-safe-search gs://my_bucket/input_file
```

### `detect-text`  ⚠️ write

Detect and extract text within an image.

```bash
gcloud ml vision detect-text IMAGE_PATH
gcloud ml vision detect-text gs://my_bucket/input_file
```

Flags: `--language-hints`

### `detect-text-pdf`  ⚠️ write

Detect and transcribe text from PDF files stored in Google Cloud Storage.

```bash
gcloud ml vision detect-text-pdf INPUT_FILE OUTPUT_PATH
gcloud ml vision detect-text-pdf gs://my_bucket/input_file
```

Flags: `--batch-size`

### `detect-text-tiff`  ⚠️ write

Detect and transcribe text from TIFF files stored in Google Cloud Storage.

```bash
gcloud ml vision detect-text-tiff INPUT_FILE OUTPUT_PATH
gcloud ml vision detect-text-tiff gs://my_bucket/input_file
```

Flags: `--batch-size`

### `detect-web`  ⚠️ write

Detect entities in an image from similar images on the web.

```bash
gcloud ml vision detect-web IMAGE_PATH
gcloud ml vision detect-web gs://my_bucket/input_file
```

Flags: `--max-results`

### `suggest-crop`  ⚠️ write

Suggest a bounding box in an image.

```bash
gcloud ml vision suggest-crop IMAGE_PATH
gcloud ml vision suggest-crop gs://my_bucket/input_file
```

Flags: `--aspect-ratios`

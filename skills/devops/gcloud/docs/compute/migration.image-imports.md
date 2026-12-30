# `gcloud compute migration image-imports`

Imports images to Google Compute Engine from Google Cloud Storage. Back to [index](index.md).

### `create`  ⚠️ write

import Virtual Disk images to Google Compute Engine.

```bash
gcloud compute migration image-imports create IMAGE_IMPORT_NAME --source-file
gcloud compute migration image-imports create my-image-import --source-file=gs://my-images-bucket/my-ubuntu22.04.vmdk --image-name=my-ubuntu-image --location=us-central1 --target-project=projects/my-project/locations/global/targetProjects/my-target-project --project=my-project
```

- `--source-file`: The path to the Google Cloud Storage file from which the image should be…
- `--location`: Resource location. To set the `location` attribute: * provide the argument…
- `--image-name`: The name of the image that will be imported to Google Compute Engine. Default…
- `--target-project`: The target project resource path to which the image will be imported. Default…

Flags: `--adaptation-modifiers`, `--additional-licenses`, `--boot-conversion`, `--description`, `--family-name`, `--generalize`, `--guest-os-features`, `--kms-key`, `--labels`, `--license-type`, `--rootfs-uuid`, `--single-region-storage`, `--skip-os-adaptation`

### `delete`  ⚠️ write

delete an Image Import resource.

```bash
gcloud compute migration image-imports delete IMAGE_IMPORT_NAME
gcloud compute migration image-imports delete my-image-import --location=us-central1
```

- `--location`: Resource location. To set the `location` attribute: * provide the argument…

### `describe`

describe an Image Import.

```bash
gcloud compute migration image-imports describe IMAGE_IMPORT_NAME
gcloud compute migration image-imports describe my-image-import --location=us-central1
```

- `--location`: Resource location. To set the `location` attribute: * provide the argument…

### `list`

list Image Imports.

```bash
gcloud compute migration image-imports list
gcloud compute migration image-imports list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

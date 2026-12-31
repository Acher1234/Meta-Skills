# `gcloud compute migration machine-image-imports`

Imports machine images to Google Compute Engine from Google Cloud Storage. Back to [index](index.md).

### `create`  ⚠️ write

import machine images to Google Compute Engine.

```bash
gcloud compute migration machine-image-imports create IMAGE_IMPORT_NAME --source-file
gcloud compute migration machine-image-imports create my-machine-image-import --source-file=gs://my-images-bucket/ub-14.04.5.ova --image-name=my-ubuntu-machine-image --location=us-central1 --target-project=projects/my-project/locations/global/targetProjects/my-target-project --project=my-project
```

- `--source-file`: The path to the Google Cloud Storage file from which the image should be…
- `--location`: Resource location. To set the `location` attribute: * provide the argument…
- `--target-project`: The target project resource path to which the machine image will be imported.…

Flags: `--adaptation-modifiers`, `--additional-licenses`, `--boot-conversion`, `--description`, `--enable-integrity-monitoring`, `--enable-vtpm`, `--generalize`, `--kms-key`, `--labels`, `--license-type`, `--machine-image-name`, `--machine-type`, `--network-interface`, `--rootfs-uuid`, `--scopes`, `--secure-boot`, `--service-account`, `--single-region-storage`, `--skip-os-adaptation`, `--tags`

### `delete`  ⚠️ write

delete an Image Import resource.

```bash
gcloud compute migration machine-image-imports delete IMAGE_IMPORT_NAME
gcloud compute migration machine-image-imports delete my-image-import --location=us-central1
```

- `--location`: Resource location. To set the `location` attribute: * provide the argument…

### `describe`

describe an Image Import.

```bash
gcloud compute migration machine-image-imports describe IMAGE_IMPORT_NAME
gcloud compute migration machine-image-imports describe my-image-import --location=us-central1
```

- `--location`: Resource location. To set the `location` attribute: * provide the argument…

### `list`

list Image Imports.

```bash
gcloud compute migration machine-image-imports list
gcloud compute migration machine-image-imports list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

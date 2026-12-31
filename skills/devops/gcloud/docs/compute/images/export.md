# `gcloud compute images`

List, create, and delete Compute Engine images. Back to [images](../images.md).

### `export`

Export a Compute Engine image.

```bash
gcloud compute images export --destination-uri (--image \| --image-family)
gcloud compute images export --image=my-image --destination-uri=gs://my-bucket/my-image.vmdk --export-format=vmdk --project=my-project
```

- `--image-family`: The family of the disk image to be exported. When a family is used instead of…
- `--image`: The name of the disk image to export.
- `--destination-uri`: The Cloud Storage URI destination for the exported virtual disk file.
- `--zone`: The zone to use when exporting the image. When you export an image, the export…
- `--export-format`: Specify the format to export to, such as `vmdk`, `vhdx`, `vpc`, or `qcow2`.

Flags: `--async`, `--cloudbuild-service-account`, `--compute-service-account`, `--image-project`, `--log-location`, `--network`, `--subnet`, `--timeout`

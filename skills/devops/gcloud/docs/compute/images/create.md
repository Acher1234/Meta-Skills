# `gcloud compute images`

List, create, and delete Compute Engine images. Back to [images](../images.md).

### `create`  ⚠️ write

Create Compute Engine images.

```bash
gcloud compute images create IMAGE_NAME (--source-disk \| --source-image \| --source-image-family \| --source-snapshot \| …)
gcloud compute images create my-image --source-disk=my-disk --source-disk-zone=us-east1-a
gcloud compute images create my-image --source-disk=my-disk --source-disk-zone=us-east1-a --source-disk-project=source-disk-project
```

- `--source-image`: The name of an image to clone. May be used with `--source-image-project` to…
- `--source-image-family`: The family of the source image. This will cause the latest non- deprecated…
- `--source-snapshot`: A source snapshot to create the image from. The value for this option can be…
- `--source-disk`: A source disk to create the image from. The value for this option can be the…
- `--source-disk-zone`: Zone of the source disk to operate on. If not specified and the `compute/zone`…

Flags: `--architecture`, `--csek-key-file`, `--description`, `--family`, `--forbidden-database-file`, `--force`, `--guest-os-features`, `--key-exchange-key-file`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--labels`, `--licenses`, `--platform-key-file`, `--require-csek-key-create`, `--resource-manager-tags`, `--signature-database-file`, `--source-disk-project`, `--source-image-project` (+2 more: `--help`)

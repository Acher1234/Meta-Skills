# `gcloud compute images`

List, create, and delete Compute Engine images. Back to [images](../images.md).

### `test-iam-permissions`

Test IAM permissions for a Compute Engine image.

```bash
gcloud compute images test-iam-permissions IMAGE --permissions
gcloud compute images test-iam-permissions my-image --permissions=compute.images.get
```

- `--permissions`: The permissions to test.

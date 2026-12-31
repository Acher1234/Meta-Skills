# `gcloud compute images`

List, create, and delete Compute Engine images. Back to [images](../images.md).

### `import`  ⚠️ write

*(DEPRECATED)* Import an image into Compute Engine.

```bash
gcloud compute images import IMAGE_NAME --cmd-deprecated
gcloud compute images import myimage-name --os=centos-7 --source-file=mysourcefile
gcloud compute images import myimage-name --data-disk --source-file=mysourcefile
```

- `--cmd-deprecated`: The command you're using is deprecated and will be removed by December 31,…
- `--zone`: Zone to use when importing the image. When you import an image, the import…
- `--os`: Specifies the OS of the disk image being imported. _OS_ must be one of:…
- `--source-file`: A local file, or the Cloud Storage URI of the virtual disk file to import. For…
- `--data-disk`: Specifies that the disk has no bootable OS installed on it. Imports the disk…

Flags: `--async`, `--aws-access-key-id`, `--aws-ami-export-location`, `--aws-ami-id`, `--aws-region`, `--aws-secret-access-key`, `--aws-session-token`, `--aws-source-ami-file-path`, `--byol`, `--cloudbuild-service-account`, `--compute-service-account`, `--description`, `--family`, `--guest-environment`, `--guest-os-features`, `--log-location`, `--network`, `--source-image`, `--storage-location`, `--subnet` (+2 more: `--help`)

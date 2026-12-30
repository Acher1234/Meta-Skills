# `gcloud compute images`

List, create, and delete Compute Engine images. Back to [images](../images.md).

### `deprecate`  ⚠️ write

Manage deprecation status of Compute Engine images.

```bash
gcloud compute images deprecate IMAGE_NAME --state
gcloud compute images deprecate IMAGE --state=DEPRECATED --obsolete-in=1d --delete-in=2d
gcloud compute images deprecate IMAGE --state=ACTIVE
```

- `--state`: The deprecation state to set on the image. _STATE_ must be one of: *ACTIVE*:::…
- `--obsolete-in`: Specifies a time duration in which the image should be marked as `OBSOLETE`.…
- `--delete-in`: Specifies a time duration in which the image should be marked as `DELETED`.…

Flags: `--delete-on`, `--deprecate-in`, `--deprecate-on`, `--obsolete-on`, `--replacement`

# `gcloud network-connectivity transports remote-profiles`

Manage Network Connectivity Center remote transport profiles. Back to [index](index.md).

### `describe`

Describe a remote transport profile.

```bash
gcloud network-connectivity transports remote-profiles describe REMOTE_TRANSPORT_PROFILE
gcloud network-connectivity transports remote-profiles describe myprofile --region=us-central1
```

- `--region`: The location Id. To set the `region` attribute: * provide the argument…

### `list`

List remote transport profiles.

```bash
gcloud network-connectivity transports remote-profiles list
gcloud network-connectivity transports remote-profiles list --region=us-east4
gcloud network-connectivity transports remote-profiles list
```

- `--region`: The region of the remote transport profiles to list. Use "-" to list all…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

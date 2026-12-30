# `gcloud vmware dns-bind-permission`

Manage DNS binding permission in Google Cloud VMware Engine. Back to [index](index.md).

### `describe`

Get all users and service accounts having bind permission.

```bash
gcloud vmware dns-bind-permission describe
gcloud vmware dns-bind-permission describe --project=my-project
gcloud vmware dns-bind-permission describe
```

### `grant`  ⚠️ write

Grants a DNS Bind Permission.

```bash
gcloud vmware dns-bind-permission grant (--service-account \| --user)
gcloud vmware dns-bind-permission grant --user=user@abc.com --project=my-project
gcloud vmware dns-bind-permission grant --user=user@abc.com
```

- `--service-account`: The consumer provided service account which needs to be granted permission to…
- `--user`: The consumer provided user which needs to be granted permission to bind with…

Flags: `--async`

### `revoke`  ⚠️ write

Revokes a DNS Bind Permission.

```bash
gcloud vmware dns-bind-permission revoke (--service-account \| --user)
gcloud vmware dns-bind-permission revoke --user=user@abc.com --project=my-project
gcloud vmware dns-bind-permission revoke --user=user@abc.com
```

- `--service-account`: The consumer provided service account whose permission needs to be revoked on…
- `--user`: The consumer provided user whose permission needs to be revoked on the…

Flags: `--async`

# `gcloud access-approval settings`

Manage Access Approval settings. Back to [index](index.md).

### `delete`  ⚠️ write

Delete Access Approval settings.

```bash
gcloud access-approval settings delete
gcloud access-approval settings delete
gcloud access-approval settings delete --folder=f1
```

- `--folder`: Folder number. Only one of --project, --folder, or --organization can be…

Flags: `--organization`, `--project`

### `get`

Get Access Approval settings.

```bash
gcloud access-approval settings get
gcloud access-approval settings get
gcloud access-approval settings get --folder=f1
```

- `--folder`: Folder number. Only one of --project, --folder, or --organization can be…

Flags: `--organization`, `--project`

### `update`  ⚠️ write

Update Access Approval settings.

```bash
gcloud access-approval settings update
gcloud access-approval settings update --project=p1 --notification_emails='foo@example.com, bar@example.com'
gcloud access-approval settings update --folder=f1 --enrolled_services=all
```

- `--project`: Project number or id. Only one of --project, --folder, or --organization can…
- `--folder`: Folder number. Only one of --project, --folder, or --organization can be…

Flags: `--active-key-version`, `--approval-policy`, `--enrolled-services`, `--notification-emails`, `--notification-pubsub-topic`, `--organization`, `--prefer-no-broad-approval-requests`, `--preferred-request-expiration-days`, `--request-scope-max-width-preference`, `--require-customer-visible-justification`

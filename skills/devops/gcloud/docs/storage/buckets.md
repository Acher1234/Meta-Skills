# `gcloud storage buckets`

Manage Cloud Storage buckets. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a bucket.

```bash
gcloud storage buckets add-iam-policy-binding URL --member --role
gcloud storage buckets add-iam-policy-binding gs://BUCKET --member=user:john.doe@example.com --role=roles/storage.objectCreator
gcloud storage buckets add-iam-policy-binding gs://BUCKET --member=allUsers --role=roles/storage.objectViewer
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Create buckets for storing objects.

```bash
gcloud storage buckets create URL …
gcloud storage buckets create gs://my-bucket gs://my-other-bucket
gcloud storage buckets create gs://my-bucket --default-storage-class=nearline --location=asia
```

- `--location`: [Location](https://cloud.google.com/storage/docs/locations) for the bucket. If…
- `--default-storage-class`: Default [storage class](https://cloud.google.com/storage/docs/storage-classes)…

Flags: `--additional-headers`, `--autoclass-terminal-storage-class`, `--default-encryption-key`, `--enable-autoclass`, `--enable-hierarchical-namespace`, `--enable-per-object-retention`, `--encryption-enforcement-file`, `--ip-filter-file`, `--labels`, `--labels-file`, `--lifecycle-file`, `--pap`, `--placement`, `--public-access-prevention`, `--recovery-point-objective`, `--retention-period`, `--rpo`, `--soft-delete-duration`, `--uniform-bucket-level-access`

### `delete`  ⚠️ write

Deletes Cloud Storage buckets.

```bash
gcloud storage buckets delete URLS …
gcloud storage buckets delete gs://my-bucket
gcloud storage buckets delete gs://my-bucket gs://my-other-bucket
```

Flags: `--additional-headers`, `--continue-on-error`

### `describe`

Describes Cloud Storage buckets.

```bash
gcloud storage buckets describe URL
gcloud storage buckets describe gs://my-bucket
gcloud storage buckets describe gs://my-bucket --format="json(name)"
```

Flags: `--additional-headers`, `--raw`

### `get-iam-policy`

Get the IAM policy for a bucket.

```bash
gcloud storage buckets get-iam-policy URL
gcloud storage buckets get-iam-policy gs://BUCKET
gcloud storage buckets get-iam-policy gs://BUCKET > policy.txt
```

### `list`

Lists Cloud Storage buckets.

```bash
gcloud storage buckets list [URLS …]
gcloud storage buckets list
gcloud storage buckets list gs://b*
```

Flags: `--additional-headers`, `--filter`, `--limit`, `--page-size`, `--raw`, `--sort-by`, `--uri`

### `relocate`  ⚠️ write

Relocates bucket between different locations.

```bash
gcloud storage buckets relocate URL
gcloud storage buckets relocate gs://my-bucket --location=us-central1
gcloud storage buckets relocate gs://my-bucket --location=us --placement=us-central1,us-east1
```

- `--location`: The final [location](https://cloud.google.com/storage/docs/locations) where…
- `--placement`: A comma-separated list of regions that form the custom…

Flags: `--destination-kms-key-name`, `--dry-run`, `--finalize`, `--operation`, `--ttl`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a bucket.

```bash
gcloud storage buckets remove-iam-policy-binding URL --member --role
gcloud storage buckets remove-iam-policy-binding gs://BUCKET --member=user:john.doe@example.com --role=roles/storage.objectCreator
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a bucket.

```bash
gcloud storage buckets set-iam-policy URLS … POLICY_FILE
gcloud storage buckets set-iam-policy gs://BUCKET POLICY-FILE
gcloud storage buckets set-iam-policy gs://b* POLICY-FILE
```

Flags: `--continue-on-error`, `--etag`

### `update`  ⚠️ write

Update bucket settings.

```bash
gcloud storage buckets update [URL …]
gcloud storage buckets update gs://my-bucket --default-storage-class=NEARLINE --requester-pays
gcloud storage buckets update gs://my-bucket --retention-period=1y36m
```

- `--default-storage-class`: Sets the default storage class for the bucket.
- `--requester-pays`: Allows you to configure a Cloud Storage bucket so that the requester pays all…
- `--retention-period`: Minimum [retention…

Flags: `--acl-file`, `--additional-headers`, `--autoclass-terminal-storage-class`, `--canned-acl`, `--continue-on-error`, `--cors-file`, `--default-encryption-key`, `--default-event-based-hold`, `--default-object-acl-file`, `--enable-autoclass`, `--encryption-enforcement-file`, `--ip-filter-file`, `--labels-file`, `--lifecycle-file`, `--lock-retention-period`, `--log-bucket`, `--log-object-prefix`, `--pap`, `--predefined-acl`, `--predefined-default-object-acl` (+28 more: `--help`)

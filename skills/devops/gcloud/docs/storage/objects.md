# `gcloud storage objects`

Manage Cloud Storage objects. Back to [index](index.md).

### `compose`  ⚠️ write

Concatenate a sequence of objects into a new composite object.

```bash
gcloud storage objects compose SOURCE … DESTINATION
gcloud storage objects compose gs://bucket/a.txt gs://bucket/b.txt gs://bucket/target.txt
gcloud storage objects compose gs://bucket/a.txt gs://bucket/b.txt gs://bucket/target.txt       --custom-contexts=key1=value1,key2=value2
```

- `--custom-contexts`: Sets custom contexts on objects. The existing custom contexts (if any) would…

Flags: `--additional-headers`, `--custom-contexts-file`, `--delete-source-objects`, `--if-generation-match`, `--if-metageneration-match`, `--retain-until`, `--retention-mode` (+1 more: `--help`)

### `describe`

Describe a Cloud Storage object.

```bash
gcloud storage objects describe URL
gcloud storage objects describe gs://bucket/my-object
gcloud storage objects describe gs://bucket/my-object --format="json(name)"
```

Flags: `--additional-headers`, `--decryption-keys`, `--fetch-encrypted-object-hashes`, `--raw`, `--soft-deleted`

### `list`

Lists Cloud Storage objects.

```bash
gcloud storage objects list URLS …
gcloud storage objects list gs://my-bucket
gcloud storage objects list gs://my-bucket/**
```

Flags: `--additional-headers`, `--decryption-keys`, `--exhaustive`, `--fetch-encrypted-object-hashes`, `--filter`, `--limit`, `--metadata-filter`, `--next-page-token`, `--page-size`, `--raw`, `--soft-deleted`, `--sort-by`, `--stat`, `--uri`

### `update`  ⚠️ write

Update Cloud Storage objects.

```bash
gcloud storage objects update [URL …]
gcloud storage objects update gs://bucket/my-object --custom-metadata=key1=value1,key2=value2
gcloud storage objects update gs://bucket/** --custom-metadata=key1=value1,key2=value2
```

- `--custom-metadata`: Sets custom metadata on objects. When used with `--preserve-posix`, POSIX…

Flags: `--acl-file`, `--additional-headers`, `--all-versions`, `--cache-control`, `--canned-acl`, `--content-disposition`, `--content-encoding`, `--content-language`, `--content-type`, `--continue-on-error`, `--custom-contexts`, `--custom-contexts-file`, `--custom-time`, `--decryption-keys`, `--encryption-key`, `--event-based-hold`, `--if-generation-match`, `--if-metageneration-match`, `--override-unlocked-retention`, `--predefined-acl` (+23 more: `--help`)

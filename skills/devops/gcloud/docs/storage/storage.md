# `gcloud storage`

Create and manage Cloud Storage buckets and objects. Back to [index](index.md).

### `cat`  ⚠️ write

Outputs the contents of one or more URLs to stdout.

```bash
gcloud storage cat URL …
gcloud storage cat gs://bucket/*.txt
gcloud storage cat -d gs://my-bucket/file.txt
```

Flags: `--additional-headers`, `--decryption-keys`, `--display-url`, `--range`

### `cp`  ⚠️ write

Upload, download, and copy Cloud Storage objects.

```bash
gcloud storage cp [SOURCE …] DESTINATION
gcloud storage cp *.txt gs://my-bucket
gcloud storage cp gs://my-bucket/*.txt .
```

Flags: `--additional-headers`, `--all-versions`, `--cache-control`, `--canned-acl`, `--content-disposition`, `--content-encoding`, `--content-language`, `--content-md5`, `--content-type`, `--continue-on-error`, `--custom-contexts`, `--custom-contexts-file`, `--custom-metadata`, `--custom-time`, `--daisy-chain`, `--decryption-keys`, `--do-not-decompress`, `--encryption-key`, `--gzip-in-flight`, `--gzip-in-flight-all` (+25 more: `--help`)

### `diagnose`  ⚠️ write

Diagnose Google Cloud Storage.

```bash
gcloud storage diagnose URL
gcloud storage diagnose gs://my-bucket
gcloud storage diagnose gs://my-bucket --test-type=UPLOAD_THROUGHPUT,DOWNLOAD_THROUGHPUT
```

- `--test-type`: Tests to run as part of this diagnosis. Following tests are supported:…

Flags: `--destination`, `--download-type`, `--export`, `--logs-path`, `--object-count`, `--object-size`, `--object-sizes`, `--process-count`, `--thread-count`, `--upload-type`

### `du`  ⚠️ write

Displays the amount of space in bytes used by storage resources.

```bash
gcloud storage du [URL …]
gcloud storage du gs://bucketname
gcloud storage du gs://bucketname/prefix/*
```

Flags: `--additional-headers`, `--all-versions`, `--exclude-name-pattern`, `--exclude-name-pattern-file`, `--metadata-filter`, `--readable-sizes`, `--summarize`, `--total`, `--zero-terminator`

### `hash`  ⚠️ write

Calculates hashes on local or cloud files.

```bash
gcloud storage hash URLS …
gcloud storage hash gs://bucket/object
gcloud storage hash /dir/object.txt --skip-crc32c --hex
```

- `--skip-crc32c`: Skip CRC32C hash calculation. Useful if command is running slow.
- `--hex`: Output hash digests in hex format. By default, digests are displayed in base64.

Flags: `--additional-headers`, `--decryption-keys`, `--skip-md5`

### `ls`  ⚠️ write

List Cloud Storage buckets and objects.

```bash
gcloud storage ls [PATH …]
gcloud storage ls
gcloud storage ls --project=my-project
```

Flags: `--additional-headers`, `--all-versions`, `--buckets`, `--decryption-keys`, `--etag`, `--exhaustive`, `--fetch-encrypted-object-hashes`, `--format`, `--full`, `--json`, `--long`, `--metadata-filter`, `--next-page-token`, `--read-paths-from-stdin`, `--readable-sizes`, `--recursive`, `--soft-deleted`

### `mv`  ⚠️ write

Moves or renames objects.

```bash
gcloud storage mv [SOURCE …] DESTINATION
gcloud storage mv gs://my_bucket/* dir
gcloud storage mv ./dir gs://my_bucket
```

Flags: `--additional-headers`, `--all-versions`, `--cache-control`, `--canned-acl`, `--content-disposition`, `--content-encoding`, `--content-language`, `--content-md5`, `--content-type`, `--continue-on-error`, `--custom-contexts`, `--custom-contexts-file`, `--custom-metadata`, `--custom-time`, `--daisy-chain`, `--decryption-keys`, `--do-not-decompress`, `--encryption-key`, `--gzip-in-flight`, `--gzip-in-flight-all` (+24 more: `--help`)

### `restore`  ⚠️ write

Restore one or more soft-deleted objects.

```bash
gcloud storage restore [URLS …]
gcloud storage restore gs://bucket#123
gcloud storage restore gs://bucket1#123 gs://bucket2#456
```

Flags: `--all-versions`, `--allow-overwrite`, `--async`, `--created-after-time`, `--created-before-time`, `--deleted-after-time`, `--deleted-before-time`, `--if-generation-match`, `--if-metageneration-match`, `--preserve-acl`, `--read-paths-from-stdin`

### `rm`  ⚠️ write

Delete objects and buckets.

```bash
gcloud storage rm [URLS …]
gcloud storage rm gs://my-bucket/my-object
gcloud storage rm gs://my-bucket/my-dir/*
```

Flags: `--additional-headers`, `--all-versions`, `--continue-on-error`, `--exclude-managed-folders`, `--if-generation-match`, `--if-metageneration-match`, `--read-paths-from-stdin`, `--recursive`

### `rsync`  ⚠️ write

Synchronize content of two buckets/directories.

```bash
gcloud storage rsync SOURCE DESTINATION
gcloud storage rsync data gs://my-bucket/data
gcloud storage rsync data gs://my-bucket/data --recursive
```

- `--recursive`: Recursively copy the contents of any directories that match the source path…

Flags: `--additional-headers`, `--cache-control`, `--canned-acl`, `--checksums-only`, `--content-disposition`, `--content-encoding`, `--content-language`, `--content-md5`, `--content-type`, `--continue-on-error`, `--custom-contexts`, `--custom-contexts-file`, `--custom-metadata`, `--custom-time`, `--decryption-keys`, `--delete-unmatched-destination-objects`, `--do-not-decompress`, `--dry-run`, `--encryption-key`, `--exclude` (+18 more: `--help`)

### `service-agent`  ⚠️ write

Manage a project's Cloud Storage service agent, which is used to perform Cloud KMS operations.

```bash
gcloud storage service-agent
gcloud storage service-agent
gcloud storage service-agent --project=my-project
```

Flags: `--authorize-cmek`

### `sign-url`  ⚠️ write

Generate a URL with embedded authentication that can be used by anyone.

```bash
gcloud storage sign-url URL …
gcloud storage sign-url gs://my-bucket/file.txt --duration=10m --impersonate-service-account=sa@my-project.iam.gserviceaccount.com
gcloud storage sign-url gs://my-bucket/file.txt --query-params=userProject=my-billing-project
```

- `--region`: Specifies the region in which the resources for which you are creating signed…
- `--duration`: Specifies the duration that the signed url should be valid for, default…
- `--query-params`: Specifies the query parameters to be used in the signed request. Possible…

Flags: `--headers`, `--http-verb`, `--path-style-url`, `--private-key-file`, `--private-key-password`

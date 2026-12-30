# `gcloud compute diagnose`

Debugging tools for Compute Engine virtual machine instances. Back to [index](index.md).

### `export-logs`  ⚠️ write

Triggers instance to gather logs and upload them to a Cloud Storage Bucket.

```bash
gcloud compute diagnose export-logs INSTANCE_NAME
gcloud compute diagnose export-logs example-instance --zone=us-central1
```

- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…

Flags: `--collect-process-traces`

### `routes`  ⚠️ write

Routes to/from Compute Engine virtual machine instances.

```bash
gcloud compute diagnose routes [NAME …] TRACEROUTE_ARGS
gcloud compute diagnose routes
```

Flags: `--container`, `--dry-run`, `--external-route-ip`, `--force-key-file-overwrite`, `--plain`, `--regexp`, `--reverse-traceroute`, `--ssh-flag`, `--ssh-key-expiration`, `--ssh-key-expire-after`, `--ssh-key-file`, `--strict-host-key-checking`, `--user`, `--zones`

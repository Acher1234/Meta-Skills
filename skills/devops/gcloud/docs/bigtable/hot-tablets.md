# `gcloud bigtable hot-tablets`

Manage Cloud Bigtable hot tablets. Back to [index](index.md).

### `list`

List hot tablets in a Cloud Bigtable cluster.

```bash
gcloud bigtable hot-tablets list CLUSTER
gcloud bigtable hot-tablets list my-cluster-id --instance=my-instance-id
gcloud bigtable hot-tablets list my-cluster-id --instance=my-instance-id --start-time="2018-08-12 03:30:00" --end-time="2018-08-13 17:00:00"
```

- `--instance`: Bigtable instance for the cluster. To set the `instance` attribute: * provide…
- `--start-time`: Start time of the time range to search for hot tablets. See $ gcloud topic…
- `--end-time`: End time of the time range to search for hot tablets. See $ gcloud topic…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

# `gcloud monitoring snoozes`

Manage Cloud Monitoring snoozes. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancels a snooze.

```bash
gcloud monitoring snoozes cancel SNOOZE
gcloud monitoring snoozes cancel MY-SNOOZE
gcloud monitoring snoozes cancel MY-SNOOZE --project=MY-PROJECT
```

### `create`  ⚠️ write

Create a new snooze.

```bash
gcloud monitoring snoozes create
gcloud monitoring snoozes create --criteria-policies=LIST_OF_POLICIES
gcloud monitoring snoozes create --snooze-from-file=MY-FILE
```

- `--criteria-policies`: The policies that the Snooze applies to. Exactly 1 alert policy is required if…
- `--snooze-from-file`: The path to a JSON or YAML file containing the snooze. Use a full or relative…

Flags: `--criteria-filter`, `--display-name`, `--end-time`, `--start-time`

### `describe`

Describe a snooze.

```bash
gcloud monitoring snoozes describe SNOOZE
gcloud monitoring snoozes describe MY-SNOOZE
gcloud monitoring snoozes describe MY-SNOOZE --format=json
```

### `list`

List snoozes.

```bash
gcloud monitoring snoozes list
gcloud monitoring snoozes list --sort-by=display_name,interval.end_time
gcloud monitoring snoozes list --sort-by="~display_name"
```

- `--sort-by`: Comma-separated list of resource field key names to sort by. The default order…

Flags: `--filter`, `--limit`, `--page-size`, `--uri`

### `update`  ⚠️ write

Updates a snooze.

```bash
gcloud monitoring snoozes update SNOOZE
gcloud monitoring snoozes update MY-SNOOZE --start-time=START_TIME --end-time=END_TIME
gcloud monitoring snoozes update --snooze-from-file=MY-FILE --fields=display_name
```

- `--start-time`: The start time for the Snooze.
- `--end-time`: The end time for the Snooze.
- `--snooze-from-file`: The path to a JSON or YAML file containing the snooze. Use a full or relative…
- `--fields`: The list of fields to update. Must specify `--snooze-from-file` if using this…

Flags: `--display-name`

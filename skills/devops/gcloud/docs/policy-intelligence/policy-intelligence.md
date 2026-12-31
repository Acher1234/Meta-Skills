# `gcloud policy-intelligence`

A platform to help administrators better understand, use, and manage policies at scale. Back to [index](index.md).

### `query-activity`  ⚠️ write

Query activities on cloud resource.

```bash
gcloud policy-intelligence query-activity --activity-type (--project)
gcloud policy-intelligence query-activity --activity-type=serviceAccountKeyLastAuthentication --project=project-id
gcloud policy-intelligence query-activity --activity-type=serviceAccountLastAuthentication --project=project-id --limit=unlimited
```

- `--activity-type`: Type of the activities. _ACTIVITY_TYPE_ must be one of:…
- `--project`: The project ID or number to query the activities.
- `--limit`: Max number of query result. Default to be 1000 and max to be unlimited, i.e.,…

Flags: `--page-size`, `--query-filter`

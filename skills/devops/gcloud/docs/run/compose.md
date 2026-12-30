# `gcloud run compose`

Support Docker Compose workflows on Cloud Run. Back to [index](index.md).

### `up`  ⚠️ write

Deploy to Cloud Run from compose specification.

```bash
gcloud run compose up [COMPOSE_FILE]
gcloud run compose up compose.yaml
gcloud run compose up compose.yaml --allow-unauthenticated
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…
- `--allow-unauthenticated`: Whether to enable allowing unauthenticated access to the service. This may…

Flags: `--build`, `--dry-run` (+1 more: `--help`)

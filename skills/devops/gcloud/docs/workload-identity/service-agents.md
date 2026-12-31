# `gcloud workload-identity service-agents`

Manage Service Agents for Workload Identity. Back to [index](index.md).

### `generate`  ⚠️ write

Generate service agents for a service producer.

```bash
gcloud workload-identity service-agents generate (--folder \| --organization \| --project) --service
```

- `--folder`: The folder number to generate service agents for.
- `--organization`: The organization number to generate service agents for.
- `--project`: The project number to generate service agents for.
- `--service`: The service producer to generate service agents for (e.g.…
- `--location`: The location for which to generate the service agents. Defaults to global.

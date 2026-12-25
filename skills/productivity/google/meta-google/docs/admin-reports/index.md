# Admin SDK — Reports — `gws admin-reports`

API `admin` `reports_v1` · 6 methods in 5 resources · 0 helpers · Discovery revision `20261209`

Workspace admin audit logs (logins, Drive, admin actions…) and usage reports. Requires a Workspace admin account.

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

Recent login events:

```bash
gws admin-reports activities list --params '{"userKey": "all", "applicationName": "login", "maxResults": 10}'
```

Drive audit for one user:

```bash
gws admin-reports activities list --params '{"userKey": "alice@example.com", "applicationName": "drive"}'
```

User usage report:

```bash
gws admin-reports userUsageReport get --params '{"userKey": "all", "date": "2026-12-01"}'
```

## Good to know

- Alias: `gws reports …` works too.

## API resources

Every method of the API, one file per resource (params, body, scopes, example).

| Command prefix | Methods | Doc |
|---|---|---|
| `gws admin-reports activities` | `list`, `watch` | [api/activities.md](api/activities.md) |
| `gws admin-reports channels` | `stop` | [api/channels.md](api/channels.md) |
| `gws admin-reports customerUsageReports` | `get` | [api/customerUsageReports.md](api/customerUsageReports.md) |
| `gws admin-reports entityUsageReports` | `get` | [api/entityUsageReports.md](api/entityUsageReports.md) |
| `gws admin-reports userUsageReport` | `get` | [api/userUsageReport.md](api/userUsageReport.md) |

## Inspect from the CLI

```bash
gws admin-reports --help                 # resources + helpers
gws admin-reports <resource> --help      # methods of a resource
gws schema admin-reports.activities.list   # params + body schema of one method
```

# `gcloud transfer agent-pools`

Manage on-premise transfer agent pools. Back to [index](index.md).

### `create`  ⚠️ write

Create a Transfer Service agent pool.

```bash
gcloud transfer agent-pools create NAME
gcloud transfer agent-pools create my-pool --display-name='daily backups'
gcloud transfer agent-pools create my-pool --display-name="daily backups" --bandwidth-limit=50
```

- `--display-name`: A modifiable name to help you identify this pool. You can include details that…
- `--bandwidth-limit`: Set how much of your bandwidth to make available to this pool's agents. A…

Flags:  (+1 more: `--help`)

### `delete`  ⚠️ write

Delete a Transfer Service agent pool.

```bash
gcloud transfer agent-pools delete NAME
gcloud transfer agent-pools delete foo
```

### `describe`

Get details about a specific agent pool.

```bash
gcloud transfer agent-pools describe NAME
gcloud transfer agent-pools describe NAME
```

### `list`

List Transfer Service transfer agent pools.

```bash
gcloud transfer agent-pools list
gcloud transfer agent-pools list
gcloud transfer agent-pools list --names=foo,bar
```

- `--names`: The names of the agent pools you want to list. Separate multiple names with…

Flags: `--limit`, `--page-size`

### `update`  ⚠️ write

Update a Transfer Service agent pool.

```bash
gcloud transfer agent-pools update NAME
gcloud transfer agent-pools update foo --clear-bandwidth-limit
gcloud transfer agent-pools update foo --clear-display-name
```

- `--clear-bandwidth-limit`: Remove the agent pool's bandwidth limit, which enables the pool's agents to…
- `--clear-display-name`: Remove the display name from the agent pool.

Flags: `--bandwidth-limit`, `--display-name`

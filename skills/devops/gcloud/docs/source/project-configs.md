# `gcloud source project-configs`

Manage Cloud Source Repositories configuration of a project. Back to [index](index.md).

### `describe`

Show details about the configuration of a project.

```bash
gcloud source project-configs describe
gcloud source project-configs describe
```

### `update`  ⚠️ write

Update the Cloud Source Repositories configuration of the current project.

```bash
gcloud source project-configs update (--disable-pushblock \| --enable-pushblock)
```

- `--disable-pushblock`: Disable PushBlock for all repositories under current project. PushBlock allows…
- `--enable-pushblock`: Enable PushBlock for all repositories under current project. PushBlock allows…

Flags: `--message-format`, `--service-account`, `--topic-project` (+3 more: `--help`)

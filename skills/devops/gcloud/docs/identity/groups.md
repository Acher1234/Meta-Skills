# `gcloud identity groups`

Manage Cloud Identity Groups. Back to [index](index.md).

### `create`  ⚠️ write

Create a new group.

```bash
gcloud identity groups create EMAIL (--customer \| --organization)
gcloud identity groups create eng-discuss@example.com --organization="example.com"
gcloud identity groups create eng-discuss@example.com --organization="example.com" --display-name="Engineer Discuss" --description="Group for engineering discussions"
```

- `--customer`: The customer ID for the customer\'s G Suite account. Example of customer:…
- `--organization`: The organization the Group being created belongs to. This can be specified…
- `--display-name`: The Group's display name.
- `--description`: An extended description to help users determine the purpose of a Group. For…

Flags: `--dynamic-user-query`, `--group-type`, `--labels`, `--with-initial-owner`

### `delete`  ⚠️ write

Delete an existing group.

```bash
gcloud identity groups delete EMAIL
gcloud identity groups delete eng-discuss@foo.com
```

### `describe`

Describe an existing group.

```bash
gcloud identity groups describe EMAIL
gcloud identity groups describe eng-discuss@foo.com
```

### `search`

Searches for Groups matching a specified query.

```bash
gcloud identity groups search (--customer \| --organization) --labels
gcloud identity groups search --organization="5149234212" --labels="cloudidentity.googleapis.com/groups.discussion_forum" --page-size=3 --page-token="ala9glealanal908"
```

- `--customer`: The customer ID for the customer's G Suite account. Example of customer:…
- `--organization`: The organization ID for the groups being searched.
- `--labels`: One or more label entries that apply to the Group. Currently supported labels…
- `--page-size`: The maximum number of results to return. Note that the number of results…
- `--page-token`: The nextPageToken value returned from a previous search request, if any.

Flags: `--view`

### `update`  ⚠️ write

Update a group.

```bash
gcloud identity groups update EMAIL
gcloud identity groups update eng-discuss@foo.com --display-name="New Engineer Discuss" --description="Group for engineering discussions"
```

- `--display-name`: Replace existing display name on group being updated.
- `--description`: Replace existing description on group being updated.

Flags: `--dynamic-user-query`, `--labels` (+2 more: `--help`)

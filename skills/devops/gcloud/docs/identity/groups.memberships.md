# `gcloud identity groups memberships`

Manage Cloud Identity Groups Memberships. Back to [index](index.md).

### `add`  ⚠️ write

Create a new membership in an existing group.

```bash
gcloud identity groups memberships add --group-email --member-email
gcloud identity groups memberships add --group-email="eng-discuss@foo.com" --member-email="user@foo.com"
```

- `--group-email`: The email address of the group the new membership is being added to.
- `--member-email`: The email address of the group or user being added to a group.

Flags: `--expiration`, `--roles`

### `check-transitive-membership`  ⚠️ write

Check a potential member for transitive membership in a group.

```bash
gcloud identity groups memberships check-transitive-membership --group-email --member-email
gcloud identity groups memberships check-transitive-membership --group-email=eng@foo.com --member-email=eng-discuss@foo.com
```

- `--group-email`: The email address of the group to check transitive membership for.
- `--member-email`: The email address of the member to check transitive membership for.

### `delete`  ⚠️ write

Delete a membership from an existing group.

```bash
gcloud identity groups memberships delete --group-email --member-email
gcloud identity groups memberships delete --group-email="eng-discuss@foo.com" --member-email="user@foo.com"
```

- `--group-email`: The email address of the group the new membership is being removed from.
- `--member-email`: The email address of the group or user being removed from the group identified…

### `describe`

Describe a membership in a group.

```bash
gcloud identity groups memberships describe --group-email --member-email
gcloud identity groups memberships describe --group-email="eng-discuss@foo.com" --member-email="user@foo.com"
```

- `--group-email`: The email address of the group whose membership is being described.
- `--member-email`: The email address of the member whose membership is being described.

### `get-membership-graph`

Get a membership graph of just a member or both a member and a group.

```bash
gcloud identity groups memberships get-membership-graph --labels --member-email
gcloud identity groups memberships get-membership-graph --member-email=eng-discuss@foo.com --labels=cloudidentity.googleapis.com/groups.discussion_forum
gcloud identity groups memberships get-membership-graph --member-email=eng-discuss@foo.com --group-email=eng@foo.com --labels=cloudidentity.googleapis.com/groups.discussion_forum
```

- `--member-email`: The email address of the member to get the membership graph for.
- `--labels`: The labels of the groups in the membership graph.
- `--group-email`: The email address of the group to constrain the membership graph with.

### `list`

List memberships in an existing group.

```bash
gcloud identity groups memberships list --group-email
gcloud identity groups memberships list --group-email="eng-discuss@foo.com" --limit=50
```

- `--group-email`: The email address of the group to show members for.
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--page-token`, `--sort-by`, `--view`

### `modify-membership-roles`  ⚠️ write

Add/remove/modify membership roles of a membership in a group.

```bash
gcloud identity groups memberships modify-membership-roles --group-email --member-email
gcloud identity groups memberships modify-membership-roles --group-email="eng-discuss@foo.com" --member-email="user@foo.com" --add-roles=OWNER
```

- `--group-email`: The email address of the group that member-email belongs to.
- `--member-email`: The email address of the group or user that is being updated
- `--add-roles`: Membership roles to be added. Currently supported MembershipRole: 'MEMBER',…

Flags:  (+2 more: `--help`)

### `search-transitive-groups`

Search transitive groups of a member.

```bash
gcloud identity groups memberships search-transitive-groups --labels --member-email
gcloud identity groups memberships search-transitive-groups --labels=cloudidentity.googleapis.com/groups.discussion_forum --member-email=eng-discuss@foo.com --page-size=10
```

- `--labels`: The labels of the transitive groups.
- `--member-email`: The email address of the member to search transitive groups for.
- `--page-size`: The maximum number of results to return.

Flags: `--page-token`

### `search-transitive-memberships`

Search transitive memberships of a group.

```bash
gcloud identity groups memberships search-transitive-memberships --group-email
gcloud identity groups memberships search-transitive-memberships --group-email=eng@foo.com --page-size=10
```

- `--group-email`: The email address of the group to search transitive memberships for.
- `--page-size`: The maximum number of results to return.

Flags: `--page-token`

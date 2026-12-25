# Google Classroom — `gws classroom`

API `classroom` `v1` · 105 methods in 24 resources · 0 helpers · Discovery revision `20261208`

Courses, rosters (teachers, students, invitations), coursework, submissions, announcements, topics and guardians.

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

List my courses:

```bash
gws classroom courses list --params '{"courseStates": ["ACTIVE"]}'
```

Create a course:

```bash
gws classroom courses create --json '{"name": "Math 101", "ownerId": "me"}'
```

List students:

```bash
gws classroom courses students list --params '{"courseId": "COURSE_ID"}'
```

Post an announcement:

```bash
gws classroom courses announcements create --params '{"courseId": "COURSE_ID"}' --json '{"text": "Exam on Friday"}'
```

## API resources

Every method of the API, one file per resource (params, body, scopes, example).

| Command prefix | Methods | Doc |
|---|---|---|
| `gws classroom courses` | `create`, `delete`, `get`, `getGradingPeriodSettings`, `list`, `patch`, `update`, `updateGradingPeriodSettings` | [api/courses.md](api/courses.md) |
| `gws classroom courses aliases` | `create`, `delete`, `list` | [api/courses.aliases.md](api/courses.aliases.md) |
| `gws classroom courses announcements` | `create`, `delete`, `get`, `getAddOnContext`, `list`, `modifyAssignees`, `patch` | [api/courses.announcements.md](api/courses.announcements.md) |
| `gws classroom courses announcements addOnAttachments` | `create`, `delete`, `get`, `list`, `patch` | [api/courses.announcements.addOnAttachments.md](api/courses.announcements.addOnAttachments.md) |
| `gws classroom courses courseWork` | `create`, `delete`, `get`, `getAddOnContext`, `list`, `modifyAssignees`, `patch`, `updateRubric` | [api/courses.courseWork.md](api/courses.courseWork.md) |
| `gws classroom courses courseWork addOnAttachments` | `create`, `delete`, `get`, `list`, `patch` | [api/courses.courseWork.addOnAttachments.md](api/courses.courseWork.addOnAttachments.md) |
| `gws classroom courses courseWork addOnAttachments studentSubmissions` | `get`, `list`, `patch` | [api/courses.courseWork.addOnAttachments.studentSubmissions.md](api/courses.courseWork.addOnAttachments.studentSubmissions.md) |
| `gws classroom courses courseWork rubrics` | `create`, `delete`, `get`, `list`, `patch` | [api/courses.courseWork.rubrics.md](api/courses.courseWork.rubrics.md) |
| `gws classroom courses courseWork studentSubmissions` | `get`, `list`, `modifyAttachments`, `patch`, `reclaim`, `return`, `turnIn` | [api/courses.courseWork.studentSubmissions.md](api/courses.courseWork.studentSubmissions.md) |
| `gws classroom courses courseWorkMaterials` | `create`, `delete`, `get`, `getAddOnContext`, `list`, `patch` | [api/courses.courseWorkMaterials.md](api/courses.courseWorkMaterials.md) |
| `gws classroom courses courseWorkMaterials addOnAttachments` | `create`, `delete`, `get`, `list`, `patch` | [api/courses.courseWorkMaterials.addOnAttachments.md](api/courses.courseWorkMaterials.addOnAttachments.md) |
| `gws classroom courses posts` | `getAddOnContext` | [api/courses.posts.md](api/courses.posts.md) |
| `gws classroom courses posts addOnAttachments` | `create`, `delete`, `get`, `list`, `patch` | [api/courses.posts.addOnAttachments.md](api/courses.posts.addOnAttachments.md) |
| `gws classroom courses posts addOnAttachments studentSubmissions` | `get`, `patch` | [api/courses.posts.addOnAttachments.studentSubmissions.md](api/courses.posts.addOnAttachments.studentSubmissions.md) |
| `gws classroom courses studentGroups` | `create`, `delete`, `list`, `patch` | [api/courses.studentGroups.md](api/courses.studentGroups.md) |
| `gws classroom courses studentGroups studentGroupMembers` | `create`, `delete`, `list` | [api/courses.studentGroups.studentGroupMembers.md](api/courses.studentGroups.studentGroupMembers.md) |
| `gws classroom courses students` | `create`, `delete`, `get`, `list` | [api/courses.students.md](api/courses.students.md) |
| `gws classroom courses teachers` | `create`, `delete`, `get`, `list` | [api/courses.teachers.md](api/courses.teachers.md) |
| `gws classroom courses topics` | `create`, `delete`, `get`, `list`, `patch` | [api/courses.topics.md](api/courses.topics.md) |
| `gws classroom invitations` | `accept`, `create`, `delete`, `get`, `list` | [api/invitations.md](api/invitations.md) |
| `gws classroom registrations` | `create`, `delete` | [api/registrations.md](api/registrations.md) |
| `gws classroom userProfiles` | `get` | [api/userProfiles.md](api/userProfiles.md) |
| `gws classroom userProfiles guardianInvitations` | `create`, `get`, `list`, `patch` | [api/userProfiles.guardianInvitations.md](api/userProfiles.guardianInvitations.md) |
| `gws classroom userProfiles guardians` | `delete`, `get`, `list` | [api/userProfiles.guardians.md](api/userProfiles.guardians.md) |

## Inspect from the CLI

```bash
gws classroom --help                 # resources + helpers
gws classroom <resource> --help      # methods of a resource
gws schema classroom.courses.create   # params + body schema of one method
```

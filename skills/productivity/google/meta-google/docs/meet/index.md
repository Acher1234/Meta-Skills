# Google Meet — `gws meet`

API `meet` `v2` · 24 methods in 9 resources · 0 helpers · Discovery revision `20261217`

Meeting spaces (create a Meet link), past conference records, participants, recordings and transcripts.

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

Create a meeting link:

```bash
gws meet spaces create --json '{}'
```

Past conferences:

```bash
gws meet conferenceRecords list
```

Participants of a conference:

```bash
gws meet conferenceRecords participants list --params '{"parent": "conferenceRecords/RECORD_ID"}'
```

Transcripts:

```bash
gws meet conferenceRecords transcripts list --params '{"parent": "conferenceRecords/RECORD_ID"}'
```

## API resources

Every method of the API, one file per resource (params, body, scopes, example).

| Command prefix | Methods | Doc |
|---|---|---|
| `gws meet conferenceRecords` | `get`, `list` | [api/conferenceRecords.md](api/conferenceRecords.md) |
| `gws meet conferenceRecords participants` | `get`, `list` | [api/conferenceRecords.participants.md](api/conferenceRecords.participants.md) |
| `gws meet conferenceRecords participants participantSessions` | `get`, `list` | [api/conferenceRecords.participants.participantSessions.md](api/conferenceRecords.participants.participantSessions.md) |
| `gws meet conferenceRecords recordings` | `get`, `list` | [api/conferenceRecords.recordings.md](api/conferenceRecords.recordings.md) |
| `gws meet conferenceRecords smartNotes` | `get`, `list` | [api/conferenceRecords.smartNotes.md](api/conferenceRecords.smartNotes.md) |
| `gws meet conferenceRecords transcripts` | `get`, `list` | [api/conferenceRecords.transcripts.md](api/conferenceRecords.transcripts.md) |
| `gws meet conferenceRecords transcripts entries` | `get`, `list` | [api/conferenceRecords.transcripts.entries.md](api/conferenceRecords.transcripts.entries.md) |
| `gws meet spaces` | `create`, `endActiveConference`, `get`, `patch` | [api/spaces.md](api/spaces.md) |
| `gws meet spaces members` | `batchUpdate`, `create`, `delete`, `get`, `list`, `patch` | [api/spaces.members.md](api/spaces.members.md) |

## Inspect from the CLI

```bash
gws meet --help                 # resources + helpers
gws meet <resource> --help      # methods of a resource
gws schema meet.conferenceRecords.get   # params + body schema of one method
```

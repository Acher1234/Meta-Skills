"""Hand-written part of the generated docs: per service alias, Discovery doc, intro, common tasks, notes.

Edit here, then re-run gen_docs.py. Every raw command in `tasks` is checked by `gen_docs.py --check`.
"""

from __future__ import annotations

# disc = Discovery file stem "<api>_<version>"; api=False → gws exposes helpers only.
SERVICES: list[dict] = [
    {
        "alias": "gmail", "disc": "gmail_v1", "title": "Gmail",
        "intro": "Read, search, send and organize email: messages, threads, drafts, labels, filters, "
                 "settings (vacation, forwarding, send-as, delegates). `userId` is almost always `me`.",
        "tasks": [
            ("Unread inbox summary", "gws gmail +triage --max 10"),
            ("Search messages (ids only)", "gws gmail users messages list --params '{\"userId\": \"me\", \"q\": \"from:boss is:unread\", \"maxResults\": 10}'"),
            ("Read one message as text", "gws gmail +read --id MESSAGE_ID --headers"),
            ("Send an email", "gws gmail +send --to alice@example.com --subject 'Hello' --body 'Hi there'"),
            ("Reply in thread", "gws gmail +reply --message-id MESSAGE_ID --body 'Thanks!'"),
            ("List labels", "gws gmail users labels list --params '{\"userId\": \"me\"}'"),
            ("Add / remove labels", "gws gmail users messages modify --params '{\"userId\": \"me\", \"id\": \"MESSAGE_ID\"}' --json '{\"addLabelIds\": [\"STARRED\"], \"removeLabelIds\": [\"UNREAD\"]}'"),
        ],
        "notes": ["Search syntax for `q`: same operators as the Gmail search box (`from:`, `has:attachment`, `newer_than:7d`, …).",
                  "`users messages list` returns only ids — use `+read` or `users messages get` for content."],
    },
    {
        "alias": "calendar", "disc": "calendar_v3", "title": "Google Calendar",
        "intro": "Calendars, events, attendees, free/busy, ACLs and settings. `calendarId` `primary` = the user's main calendar. "
                 "Times are RFC 3339 with offset (`2026-06-17T09:00:00+02:00`).",
        "tasks": [
            ("Agenda (today / week)", "gws calendar +agenda --today"),
            ("List events in a window", "gws calendar events list --params '{\"calendarId\": \"primary\", \"timeMin\": \"2026-12-14T00:00:00Z\", \"timeMax\": \"2026-12-21T00:00:00Z\", \"singleEvents\": true, \"orderBy\": \"startTime\"}'"),
            ("Create an event", "gws calendar +insert --summary 'Standup' --start '2026-12-15T09:00:00+02:00' --end '2026-12-15T09:15:00+02:00' --attendee alice@example.com"),
            ("Move / edit an event", "gws calendar events patch --params '{\"calendarId\": \"primary\", \"eventId\": \"EVENT_ID\"}' --json '{\"summary\": \"New title\"}'"),
            ("Delete an event", "gws calendar events delete --params '{\"calendarId\": \"primary\", \"eventId\": \"EVENT_ID\"}'"),
            ("Find free time", "gws calendar freebusy query --json '{\"timeMin\": \"2026-12-15T08:00:00Z\", \"timeMax\": \"2026-12-15T18:00:00Z\", \"items\": [{\"id\": \"primary\"}]}'"),
            ("List my calendars", "gws calendar calendarList list"),
        ],
        "notes": ["`singleEvents: true` expands recurring events; required for `orderBy: startTime`."],
    },
    {
        "alias": "drive", "disc": "drive_v3", "title": "Google Drive",
        "intro": "Files, folders, shared drives, permissions (sharing), comments, revisions and change feeds. "
                 "Folders are files with `mimeType` `application/vnd.google-apps.folder`.",
        "tasks": [
            ("Search files", "gws drive files list --params '{\"q\": \"name contains '\\''report'\\'' and trashed = false\", \"pageSize\": 10, \"fields\": \"files(id,name,mimeType,webViewLink)\"}'"),
            ("File metadata", "gws drive files get --params '{\"fileId\": \"FILE_ID\", \"fields\": \"id,name,mimeType,size,webViewLink,parents\"}'"),
            ("Upload a file", "gws drive +upload ./report.pdf --parent FOLDER_ID"),
            ("Download a binary file", "gws drive files get --params '{\"fileId\": \"FILE_ID\", \"alt\": \"media\"}' -o ./file.pdf"),
            ("Export a Google Doc to PDF", "gws drive files export --params '{\"fileId\": \"FILE_ID\", \"mimeType\": \"application/pdf\"}' -o ./doc.pdf"),
            ("Create a folder", "gws drive files create --json '{\"name\": \"Reports\", \"mimeType\": \"application/vnd.google-apps.folder\", \"parents\": [\"PARENT_ID\"]}'"),
            ("Share with someone", "gws drive permissions create --params '{\"fileId\": \"FILE_ID\"}' --json '{\"type\": \"user\", \"role\": \"reader\", \"emailAddress\": \"alice@example.com\"}'"),
            ("Move to trash", "gws drive files update --params '{\"fileId\": \"FILE_ID\"}' --json '{\"trashed\": true}'"),
        ],
        "notes": ["`files list` returns trashed files too unless `q` contains `trashed = false`.",
                  "Always pass `fields` to get more than id/name; on shared drives add `supportsAllDrives: true`.",
                  "`files delete` is permanent — prefer `files update` with `trashed: true`."],
    },
    {
        "alias": "sheets", "disc": "sheets_v4", "title": "Google Sheets",
        "intro": "Spreadsheets, cell values and formatting. Ranges use A1 notation (`Sheet1!A1:C10`) — always single-quote "
                 "JSON in bash because `!` triggers history expansion.",
        "tasks": [
            ("Read a range", "gws sheets +read --spreadsheet SHEET_ID --range 'Sheet1!A1:D10'"),
            ("Append rows", "gws sheets +append --spreadsheet SHEET_ID --json-values '[[\"Alice\", 95], [\"Bob\", 80]]'"),
            ("Overwrite a range", "gws sheets spreadsheets values update --params '{\"spreadsheetId\": \"SHEET_ID\", \"range\": \"Sheet1!A1\", \"valueInputOption\": \"USER_ENTERED\"}' --json '{\"values\": [[\"Name\", \"Score\"]]}'"),
            ("Create a spreadsheet", "gws sheets spreadsheets create --json '{\"properties\": {\"title\": \"Q1 Budget\"}}'"),
            ("List tabs", "gws sheets spreadsheets get --params '{\"spreadsheetId\": \"SHEET_ID\", \"fields\": \"sheets.properties\"}'"),
        ],
        "notes": ["Structure / formatting changes (add tab, colors, merge…) go through `spreadsheets batchUpdate`."],
    },
    {
        "alias": "docs", "disc": "docs_v1", "title": "Google Docs",
        "intro": "Read a document's structure and edit it. All edits (insert text, styles, tables, images) go through "
                 "`documents batchUpdate`; `+write` covers plain append.",
        "tasks": [
            ("Read a document", "gws docs documents get --params '{\"documentId\": \"DOC_ID\"}'"),
            ("Create a document", "gws docs documents create --json '{\"title\": \"Meeting notes\"}'"),
            ("Append text", "gws docs +write --document DOC_ID --text 'New paragraph'"),
            ("Insert text at a position", "gws docs documents batchUpdate --params '{\"documentId\": \"DOC_ID\"}' --json '{\"requests\": [{\"insertText\": {\"location\": {\"index\": 1}, \"text\": \"Title\\n\"}}]}'"),
        ],
        "notes": ["Plain-text export of a Doc: `gws drive files export` with `mimeType` `text/plain`."],
    },
    {
        "alias": "slides", "disc": "slides_v1", "title": "Google Slides",
        "intro": "Presentations, pages (slides) and their elements. Like Docs, every edit is a `presentations batchUpdate` request.",
        "tasks": [
            ("Read a presentation", "gws slides presentations get --params '{\"presentationId\": \"PRES_ID\"}'"),
            ("Create a presentation", "gws slides presentations create --json '{\"title\": \"Quarterly review\"}'"),
            ("Add a slide", "gws slides presentations batchUpdate --params '{\"presentationId\": \"PRES_ID\"}' --json '{\"requests\": [{\"createSlide\": {\"slideLayoutReference\": {\"predefinedLayout\": \"TITLE_AND_BODY\"}}}]}'"),
            ("Slide thumbnail", "gws slides presentations pages getThumbnail --params '{\"presentationId\": \"PRES_ID\", \"pageObjectId\": \"PAGE_ID\"}'"),
        ],
        "notes": [],
    },
    {
        "alias": "tasks", "disc": "tasks_v1", "title": "Google Tasks",
        "intro": "Task lists and tasks (title, notes, due date, completion, subtasks). Default list id: `@default`.",
        "tasks": [
            ("List task lists", "gws tasks tasklists list"),
            ("List open tasks", "gws tasks tasks list --params '{\"tasklist\": \"@default\", \"showCompleted\": false}'"),
            ("Add a task", "gws tasks tasks insert --params '{\"tasklist\": \"@default\"}' --json '{\"title\": \"Send report\", \"due\": \"2026-12-20T00:00:00Z\"}'"),
            ("Complete a task", "gws tasks tasks patch --params '{\"tasklist\": \"@default\", \"task\": \"TASK_ID\"}' --json '{\"status\": \"completed\"}'"),
        ],
        "notes": ["`due` keeps only the date part; the time is ignored by Google Tasks."],
    },
    {
        "alias": "people", "disc": "people_v1", "title": "People (Contacts)",
        "intro": "Contacts, contact groups, the user's own profile and the domain directory. Always pass `personFields` / "
                 "`readMask` (which fields to return). Resource names look like `people/c123…`; the user is `people/me`.",
        "tasks": [
            ("List my contacts", "gws people people connections list --params '{\"resourceName\": \"people/me\", \"personFields\": \"names,emailAddresses,phoneNumbers\", \"pageSize\": 50}'"),
            ("Search contacts", "gws people people searchContacts --params '{\"query\": \"alice\", \"readMask\": \"names,emailAddresses\"}'"),
            ("My profile", "gws people people get --params '{\"resourceName\": \"people/me\", \"personFields\": \"names,emailAddresses\"}'"),
            ("Create a contact", "gws people people createContact --json '{\"names\": [{\"givenName\": \"Alice\"}], \"emailAddresses\": [{\"value\": \"alice@example.com\"}]}'"),
            ("Search the company directory", "gws people people searchDirectoryPeople --params '{\"query\": \"alice\", \"readMask\": \"names,emailAddresses\", \"sources\": [\"DIRECTORY_SOURCE_TYPE_DOMAIN_PROFILE\"]}'"),
        ],
        "notes": ["Create / update / delete need the `contacts` scope; `contacts.readonly` is enough to read."],
    },
    {
        "alias": "chat", "disc": "chat_v1", "title": "Google Chat",
        "intro": "Spaces (rooms, group chats, DMs), messages, members, reactions, attachments. Names are full resource "
                 "paths: `spaces/AAAA`, `spaces/AAAA/messages/BBBB`. Requires the Google Chat API enabled in the Cloud project.",
        "tasks": [
            ("List spaces", "gws chat spaces list --params '{\"pageSize\": 50}'"),
            ("Only named spaces (teams)", "gws chat spaces list --params '{\"filter\": \"spaceType = \\\"SPACE\\\"\"}'"),
            ("Recent messages in a space", "gws chat spaces messages list --params '{\"parent\": \"spaces/SPACE_ID\", \"pageSize\": 20, \"orderBy\": \"createTime desc\"}'"),
            ("Send a message", "gws chat +send --space spaces/SPACE_ID --text 'Deploy complete'"),
            ("Reply in a thread", "gws chat spaces messages create --params '{\"parent\": \"spaces/SPACE_ID\", \"messageReplyOption\": \"REPLY_MESSAGE_FALLBACK_TO_NEW_THREAD\"}' --json '{\"text\": \"On it\", \"thread\": {\"name\": \"spaces/SPACE_ID/threads/THREAD_ID\"}}'"),
            ("List members", "gws chat spaces members list --params '{\"parent\": \"spaces/SPACE_ID\"}'"),
        ],
        "notes": [],
    },
    {
        "alias": "forms", "disc": "forms_v1", "title": "Google Forms",
        "intro": "Create forms, edit questions (via `forms batchUpdate`) and read responses.",
        "tasks": [
            ("Create a form", "gws forms forms create --json '{\"info\": {\"title\": \"Feedback\"}}'"),
            ("Read a form", "gws forms forms get --params '{\"formId\": \"FORM_ID\"}'"),
            ("Add a question", "gws forms forms batchUpdate --params '{\"formId\": \"FORM_ID\"}' --json '{\"requests\": [{\"createItem\": {\"item\": {\"title\": \"Rating\", \"questionItem\": {\"question\": {\"scaleQuestion\": {\"low\": 1, \"high\": 5}}}}, \"location\": {\"index\": 0}}}]}'"),
            ("List responses", "gws forms forms responses list --params '{\"formId\": \"FORM_ID\"}'"),
        ],
        "notes": ["`forms create` only accepts `info.title`; add questions afterwards with `batchUpdate`."],
    },
    {
        "alias": "keep", "disc": "keep_v1", "title": "Google Keep",
        "intro": "Notes (text or checklist), attachments and note sharing. Workspace (business) accounts only.",
        "tasks": [
            ("List notes", "gws keep notes list"),
            ("Create a note", "gws keep notes create --json '{\"title\": \"Ideas\", \"body\": {\"text\": {\"text\": \"First idea\"}}}'"),
            ("Read a note", "gws keep notes get --params '{\"name\": \"notes/NOTE_ID\"}'"),
        ],
        "notes": [],
    },
    {
        "alias": "meet", "disc": "meet_v2", "title": "Google Meet",
        "intro": "Meeting spaces (create a Meet link), past conference records, participants, recordings and transcripts.",
        "tasks": [
            ("Create a meeting link", "gws meet spaces create --json '{}'"),
            ("Past conferences", "gws meet conferenceRecords list"),
            ("Participants of a conference", "gws meet conferenceRecords participants list --params '{\"parent\": \"conferenceRecords/RECORD_ID\"}'"),
            ("Transcripts", "gws meet conferenceRecords transcripts list --params '{\"parent\": \"conferenceRecords/RECORD_ID\"}'"),
        ],
        "notes": [],
    },
    {
        "alias": "classroom", "disc": "classroom_v1", "title": "Google Classroom",
        "intro": "Courses, rosters (teachers, students, invitations), coursework, submissions, announcements, topics and guardians.",
        "tasks": [
            ("List my courses", "gws classroom courses list --params '{\"courseStates\": [\"ACTIVE\"]}'"),
            ("Create a course", "gws classroom courses create --json '{\"name\": \"Math 101\", \"ownerId\": \"me\"}'"),
            ("List students", "gws classroom courses students list --params '{\"courseId\": \"COURSE_ID\"}'"),
            ("Post an announcement", "gws classroom courses announcements create --params '{\"courseId\": \"COURSE_ID\"}' --json '{\"text\": \"Exam on Friday\"}'"),
        ],
        "notes": [],
    },
    {
        "alias": "script", "disc": "script_v1", "title": "Apps Script",
        "intro": "Apps Script projects: create, read/update source files, versions, deployments, run functions, list executions. "
                 "`+push` uploads local files to a project.",
        "tasks": [
            ("Create a project", "gws script projects create --json '{\"title\": \"My automation\"}'"),
            ("Read the source", "gws script projects getContent --params '{\"scriptId\": \"SCRIPT_ID\"}'"),
            ("Push local files", "gws script +push --script SCRIPT_ID"),
            ("Run a function", "gws script scripts run --params '{\"scriptId\": \"SCRIPT_ID\"}' --json '{\"function\": \"main\"}'"),
        ],
        "notes": ["`scripts run` needs the script deployed as an API executable and the same Cloud project as the OAuth client."],
    },
    {
        "alias": "events", "disc": "workspaceevents_v1", "title": "Workspace Events",
        "intro": "Subscribe to changes in Chat, Meet or Drive resources and receive them through Pub/Sub. "
                 "`+subscribe` streams events as NDJSON; `+renew` keeps subscriptions alive.",
        "tasks": [
            ("List subscriptions", "gws events subscriptions list --params '{\"filter\": \"event_types:\\\"google.workspace.chat.message.v1.created\\\"\"}'"),
            ("Subscribe and stream (once)", "gws events +subscribe --target //chat.googleapis.com/spaces/SPACE_ID --event-types google.workspace.chat.message.v1.created --project PROJECT_ID --once"),
            ("Renew subscriptions expiring soon", "gws events +renew --all --within 2d"),
        ],
        "notes": ["Needs a Google Cloud Pub/Sub topic and the `GOOGLE_WORKSPACE_PROJECT_ID` project."],
    },
    {
        "alias": "admin-reports", "disc": "admin_reports_v1", "title": "Admin SDK — Reports",
        "intro": "Workspace admin audit logs (logins, Drive, admin actions…) and usage reports. Requires a Workspace admin account.",
        "tasks": [
            ("Recent login events", "gws admin-reports activities list --params '{\"userKey\": \"all\", \"applicationName\": \"login\", \"maxResults\": 10}'"),
            ("Drive audit for one user", "gws admin-reports activities list --params '{\"userKey\": \"alice@example.com\", \"applicationName\": \"drive\"}'"),
            ("User usage report", "gws admin-reports userUsageReport get --params '{\"userKey\": \"all\", \"date\": \"2026-12-01\"}'"),
        ],
        "notes": ["Alias: `gws reports …` works too."],
    },
    {
        "alias": "modelarmor", "disc": "modelarmor_v1", "api": False, "title": "Model Armor",
        "intro": "Google Cloud Model Armor: screen prompts and model responses (prompt injection, PII, harmful content) "
                 "through a template. Also usable on any gws call with `--sanitize TEMPLATE`.",
        "tasks": [
            ("Create a template", "gws modelarmor +create-template --project PROJECT_ID --location us-central1 --template-id my-tmpl --preset jailbreak"),
            ("Sanitize a prompt", "gws modelarmor +sanitize-prompt --template projects/PROJECT_ID/locations/us-central1/templates/my-tmpl --text 'user input'"),
            ("Sanitize a response", "gws modelarmor +sanitize-response --template projects/PROJECT_ID/locations/us-central1/templates/my-tmpl --text 'model output'"),
        ],
        "notes": ["Needs the `cloud-platform` scope and a Cloud project with the Model Armor API enabled.",
                  "gws exposes only the helpers for this service (no raw `projects locations templates …` methods)."],
    },
    {
        "alias": "workflow", "disc": None, "title": "Workflows (cross-service)",
        "intro": "Helper-only service: ready-made multi-service actions (calendar + tasks + gmail + drive + chat). No raw API methods.",
        "tasks": [
            ("Standup summary", "gws workflow +standup-report"),
            ("Prepare next meeting", "gws workflow +meeting-prep"),
            ("Email → task", "gws workflow +email-to-task --message-id MESSAGE_ID"),
            ("Weekly digest", "gws workflow +weekly-digest"),
        ],
        "notes": ["Alias: `gws wf …`."],
    },
]

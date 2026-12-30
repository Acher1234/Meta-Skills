# `gcloud audit-manager audit-schedules`

Command group for Audit Manager Audit Schedules. Back to [index](index.md).

### `create`  ⚠️ write

Create Audit Schedule.

```bash
gcloud audit-manager audit-schedules create --audit-schedule-id --compliance-framework (--folder \| --organization \| --project) --frequency (--gcs-uri) --location --report-format --start-time
gcloud audit-manager audit-schedules create --project=123 --location=us-central1 --audit-schedule-id=my-schedule --compliance-framework=organizations/ORGANIZATION_ID/locations/global/frameworks/builtin-nist-800-53-revision5 --report-format=odf --gcs-uri=gs://testbucketauditmanager --start-time="2026-03-01T00:00:00Z" --frequency=DAILY
gcloud audit-manager audit-schedules create --project=123 --location=us-central1 --audit-schedule-id=my-schedule --compliance-framework=organizations/ORGANIZATION_ID/locations/global/frameworks/builtin-nist-800-53-revision5 --report-format=odf --report-export-formats=pdf --gcs-uri=gs://testbucketauditmanager --start-time="2026-03-01T00:00:00Z" --frequency=DAILY
```

- `--location`: The location where the audit schedule should be created.
- `--folder`: Folder Id for which to create audit schedule
- `--organization`: Organization Id for which to create audit schedule
- `--project`: Project Id for which to create audit schedule
- `--audit-schedule-id`: ID to use for the audit schedule.

Flags: `--compliance-framework`, `--display-name`, `--end-time`, `--endpoint-mode`, `--frequency`, `--gcs-uri`, `--parameter-overrides`, `--report-export-formats`, `--report-format`, `--start-time`, `--time-zone`

### `describe`

Describe Audit Schedule.

```bash
gcloud audit-manager audit-schedules describe AUDIT_SCHEDULE
gcloud audit-manager audit-schedules describe projects/123/locations/us-central1/auditSchedules/my-schedule
gcloud audit-manager audit-schedules describe my-schedule --project=123 --location=us-central1
```

- `--location`: The location for the audit_schedule. To set the `location` attribute: *…

Flags: `--endpoint-mode`, `--folder`, `--organization`

### `list`

List Audit Schedules.

```bash
gcloud audit-manager audit-schedules list (--folder \| --organization \| --project) --location
gcloud audit-manager audit-schedules list --project=123 --location=us-central1
```

- `--location`: The location where audit schedules should be listed.
- `--folder`: Folder Id for which to list audit schedules
- `--organization`: Organization Id for which to list audit schedules
- `--project`: Project Id for which to list audit schedules

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update Audit Schedule.

```bash
gcloud audit-manager audit-schedules update AUDIT_SCHEDULE --state
gcloud audit-manager audit-schedules update projects/123/locations/us-central1/auditSchedules/my-schedule --state=paused
gcloud audit-manager audit-schedules update my-schedule --project=123 --location=us-central1 --state=paused
```

- `--state`: State to update the audit schedule to. _STATE_ must be one of: *active*,…
- `--location`: The location for the audit_schedule. To set the `location` attribute: *…

Flags: `--endpoint-mode`, `--folder`, `--organization`

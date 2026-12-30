# `gcloud compute interconnects application-awareness`

Read and manipulate configuration for application awareness on Compute Engine interconnect. Back to [index](index.md).

### `configure-bandwidth-percentage-policy`  ⚠️ write

Configure bandwidth percentage policy for application awareness configuration of a Compute Engine interconnect.

```bash
gcloud compute interconnects application-awareness configure-bandwidth-percentage-policy NAME --bandwidth-percentages
gcloud compute interconnects application-awareness configure-bandwidth-percentage-policy example-interconnect
```

- `--bandwidth-percentages`: A list of bandwidth percentages, for configuring the bandwidth percentage…

Flags: `--enabled`, `--profile-description`

### `configure-shaper-average-percentage`  ⚠️ write

Configure shaper average percentage for application awareness configuration of a Compute Engine interconnect.

```bash
gcloud compute interconnects application-awareness configure-shaper-average-percentage NAME --bandwidth-percentages
gcloud compute interconnects application-awareness configure-shaper-average-percentage example-interconnect
```

- `--bandwidth-percentages`: A list of bandwidth percentages, for configuring the bandwidth percentage…

Flags: `--enabled`, `--profile-description`

### `configure-strict-priority-policy`  ⚠️ write

Configure strict priority policy for application awareness configuration of a Compute Engine interconnect.

```bash
gcloud compute interconnects application-awareness configure-strict-priority-policy NAME
gcloud compute interconnects application-awareness configure-strict-priority-policy example-interconnect
```

Flags: `--enabled`, `--profile-description`

### `delete`  ⚠️ write

Delete application awareness configuration of a Compute Engine interconnect.

```bash
gcloud compute interconnects application-awareness delete NAME
gcloud compute interconnects application-awareness delete example-interconnect
```

### `get-config`

Get application awareness configuration of a Compute Engine interconnect.

```bash
gcloud compute interconnects application-awareness get-config NAME
gcloud compute interconnects application-awareness get-config example-interconnect
```

### `update`

Updates application awareness configuration of a Compute Engine interconnect.

```bash
gcloud compute interconnects application-awareness update NAME
gcloud compute interconnects application-awareness update example-interconnect application-awareness update --enabled --profile-description="Some string"
```

- `--enabled`: Enable or disable application awareness on the interconnect. Application…
- `--profile-description`: Add profile description for application awareness.

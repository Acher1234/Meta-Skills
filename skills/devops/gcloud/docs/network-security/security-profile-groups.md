# `gcloud network-security security-profile-groups`

Manage Network Security - Security Profile Groups. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Security Profile Group.

```bash
gcloud network-security security-profile-groups create SECURITY_PROFILE_GROUP
gcloud network-security security-profile-groups create my-security-profile-group --organization=1234 --location=global --threat-prevention-profile=`organizations/ORGANIZATION_ID/locations/global/securityProfiles/my-security-profile` --description='optional description'
```

- `--location`: location of the security_profile_group - Global. To set the `location`…
- `--organization`: Organization ID of Security Profile Group To set the `organization` attribute:…
- `--threat-prevention-profile`: ID of the threat_prevention_profile or fully qualified identifier for the…
- `--description`: Brief description of the security profile group

Flags: `--async`, `--custom-intercept-profile`, `--custom-intercept-profile-location`, `--custom-intercept-profile-organization`, `--custom-intercept-profile-project`, `--custom-mirroring-profile`, `--custom-mirroring-profile-location`, `--custom-mirroring-profile-organization`, `--custom-mirroring-profile-project`, `--labels`, `--threat-prevention-profile-location`, `--threat-prevention-profile-organization`, `--threat-prevention-profile-project`, `--url-filtering-profile`, `--url-filtering-profile-location`, `--url-filtering-profile-organization`, `--url-filtering-profile-project`, `--wildfire-analysis-profile`, `--wildfire-analysis-profile-location`, `--wildfire-analysis-profile-organization` (+1 more: `--help`)

### `delete`  ⚠️ write

Delete a Security Profile Group.

```bash
gcloud network-security security-profile-groups delete SECURITY_PROFILE_GROUP
gcloud network-security security-profile-groups delete my-security-profile-group --organization=1234 --location=global
```

- `--location`: location of the security_profile_group - Global. To set the `location`…
- `--organization`: Organization ID of Security Profile Group To set the `organization` attribute:…

Flags: `--async`

### `describe`

Describe a Security Profile Group.

```bash
gcloud network-security security-profile-groups describe SECURITY_PROFILE_GROUP
gcloud network-security security-profile-groups describe my-security-profile-group --organization=1234 --location=global
```

- `--location`: location of the security_profile_group - Global. To set the `location`…
- `--organization`: Organization ID of Security Profile Group To set the `organization` attribute:…

### `list`

List Security Profile Groups.

```bash
gcloud network-security security-profile-groups list --location
gcloud network-security security-profile-groups list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--organization`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Security Profile Group.

```bash
gcloud network-security security-profile-groups update SECURITY_PROFILE_GROUP
gcloud network-security security-profile-groups update my-security-profile-group --organization=1234 --location=global --threat-prevention-profile=`organizations/ORGANIZATION_ID/locations/global/securityProfiles/my-new-security-profile` --description='New Security Profile of type threat prevention'
```

- `--location`: location of the security_profile_group - Global. To set the `location`…
- `--organization`: Organization ID of Security Profile Group To set the `organization` attribute:…
- `--threat-prevention-profile`: ID of the threat_prevention_profile or fully qualified identifier for the…
- `--description`: Brief description of the security profile group

Flags: `--async`, `--threat-prevention-profile-location`, `--threat-prevention-profile-organization`, `--threat-prevention-profile-project`, `--url-filtering-profile`, `--url-filtering-profile-location`, `--url-filtering-profile-organization`, `--url-filtering-profile-project`, `--wildfire-analysis-profile`, `--wildfire-analysis-profile-location`, `--wildfire-analysis-profile-organization`, `--wildfire-analysis-profile-project` (+6 more: `--help`)

# `gcloud builds triggers update`

Update Triggers in Google Cloud Build. Back to [triggers.update](../triggers.update.md).

### `bitbucketserver`  ⚠️ write

Updates Bitbucket Server trigger used by Cloud Build.

```bash
gcloud builds triggers update bitbucketserver TRIGGER (--trigger-config)
gcloud builds triggers update bitbucketserver my-trigger --branch-pattern=".*"
gcloud builds triggers update bitbucketserver my-trigger --build-config="cloudbuild.yaml"
```

- `--trigger-config`: Path to Build Trigger config file (JSON or YAML format). For more details, see…
- `--region`: The Cloud location for the trigger. To set the `region` attribute: * provide…
- `--branch-pattern`: A regular expression specifying which git branches to match. This pattern is…
- `--build-config`: Path to a YAML or JSON file containing the build configuration in the…

Flags: `--bitbucket-server-config-resource`, `--comment-control`, `--description`, `--dockerfile`, `--dockerfile-dir`, `--dockerfile-image`, `--ignored-files`, `--included-files`, `--inline-config`, `--project-key`, `--pull-request-pattern`, `--repo-slug`, `--require-approval`, `--service-account`, `--tag-pattern` (+3 more: `--help`)

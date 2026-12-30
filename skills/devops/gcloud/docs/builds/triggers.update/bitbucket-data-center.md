# `gcloud builds triggers update`

Update Triggers in Google Cloud Build. Back to [triggers.update](../triggers.update.md).

### `bitbucket-data-center`  ⚠️ write

Updates Bitbucket Data Center trigger used by Cloud Build.

```bash
gcloud builds triggers update bitbucket-data-center TRIGGER (--trigger-config)
gcloud builds triggers update bitbucket-data-center my-trigger --branch-pattern=".*"
gcloud builds triggers update bitbucket-data-center my-trigger --build-config="cloudbuild.yaml"
```

- `--trigger-config`: Path to Build Trigger config file (JSON or YAML format). For more details, see…
- `--region`: The Cloud location for the trigger. To set the `region` attribute: * provide…
- `--branch-pattern`: A regular expression specifying which git branches to match. This pattern is…
- `--build-config`: Path to a YAML or JSON file containing the build configuration in the…

Flags: `--comment-control`, `--description`, `--dockerfile`, `--dockerfile-dir`, `--dockerfile-image`, `--ignored-files`, `--included-files`, `--inline-config`, `--pull-request-pattern`, `--repository`, `--require-approval`, `--service-account`, `--tag-pattern` (+3 more: `--help`)

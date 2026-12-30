# `gcloud builds triggers create`

Create build triggers for Google Cloud Build. Back to [triggers.create](../triggers.create.md).

### `github`  ⚠️ write

Create a build trigger for a GitHub repository.

```bash
gcloud builds triggers create github (--trigger-config)
gcloud builds triggers create github --name="my-trigger" --service-account="projects/my-project/serviceAccounts/my-byosa@my-project.iam.gserviceaccount.com" --repo-owner="GoogleCloudPlatform" --repo-name="cloud-builders" --branch-pattern=".*" --build-config="cloudbuild.yaml"
gcloud builds triggers create github --name="my-trigger" --service-account="projects/my-project/serviceAccounts/my-byosa@my-project.iam.gserviceaccount.com" --repo-owner="GoogleCloudPlatform" --repo-name="cloud-builders" --pull-request-pattern="^master$" --build-config="cloudbuild.yaml"
```

- `--trigger-config`: Path to Build Trigger config file (JSON or YAML format). For more details, see…
- `--region`: The region of the Cloud Build Service to use. Must be set to a supported…
- `--name`: Build trigger name.
- `--service-account`: The service account used for all user-controlled operations including…
- `--repo-owner`: Owner of the GitHub Repository (1st gen).

Flags: `--branch-pattern`, `--build-config`, `--comment-control`, `--description`, `--dockerfile`, `--dockerfile-dir`, `--dockerfile-image`, `--enterprise-config`, `--ignored-files`, `--include-logs-with-status`, `--included-files`, `--inline-config`, `--pull-request-pattern`, `--repo-name`, `--repository`, `--require-approval`, `--substitutions`, `--tag-pattern`

# `gcloud builds triggers create`

Create build triggers for Google Cloud Build. Back to [triggers.create](../triggers.create.md).

### `bitbucketserver`  ⚠️ write

Create a build trigger for a Bitbucket Server repository.

```bash
gcloud builds triggers create bitbucketserver (--trigger-config)
gcloud builds triggers create bitbucketserver --name="my-trigger" --service-account="projects/my-project/serviceAccounts/my-byosa@my-project.iam.gserviceaccount.com" --project-key="GoogleCloudPlatform" --repo-slug="cloud-builders" --bitbucket-server-config-resource="projects/1234/locations/global/bitbucketServerConfigs/5678" --branch-pattern=".*" --build-config="cloudbuild.yaml"
gcloud builds triggers create bitbucketserver --name="my-trigger" --service-account="projects/my-project/serviceAccounts/my-byosa@my-project.iam.gserviceaccount.com" --project-key="GoogleCloudPlatform" --repo-slug="cloud-builders" --bitbucket-server-config-resource="projects/1234/locations/global/bitbucketServerConfigs/5678" --pull-request-pattern="^main$" --build-config="cloudbuild.yaml"
```

- `--trigger-config`: Path to Build Trigger config file (JSON or YAML format). For more details, see…
- `--region`: The region of the Cloud Build Service to use. Must be set to a supported…
- `--name`: Build trigger name.
- `--service-account`: The service account used for all user-controlled operations including…
- `--project-key`: Bitbucket Server project key.

Flags: `--bitbucket-server-config-resource`, `--branch-pattern`, `--build-config`, `--comment-control`, `--description`, `--dockerfile`, `--dockerfile-dir`, `--dockerfile-image`, `--ignored-files`, `--included-files`, `--inline-config`, `--pull-request-pattern`, `--repo-slug`, `--require-approval`, `--substitutions`, `--tag-pattern`

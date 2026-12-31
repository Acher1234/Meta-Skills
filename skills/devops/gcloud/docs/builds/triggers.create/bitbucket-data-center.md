# `gcloud builds triggers create`

Create build triggers for Google Cloud Build. Back to [triggers.create](../triggers.create.md).

### `bitbucket-data-center`  ⚠️ write

Create a build trigger for a 2nd-gen Bitbucket Data Center repository.

```bash
gcloud builds triggers create bitbucket-data-center (--trigger-config)
gcloud builds triggers create bitbucket-data-center --name="my-trigger" --service-account="projects/my-project/serviceAccounts/my-byosa@my-project.iam.gserviceaccount.com" --repository="projects/1234/locations/us-central1/connections/myconn/repositories/myrepo" --branch-pattern=".*" --build-config="cloudbuild.yaml" --region=us-central1
gcloud builds triggers create bitbucket-data-center --name="my-trigger" --service-account="projects/my-project/serviceAccounts/my-byosa@my-project.iam.gserviceaccount.com" --repository="projects/1234/locations/us-central1/connections/myconn/repositories/myrepo" --build-config="cloudbuild.yaml" --pull-request-pattern="^main$" --region=us-central1
```

- `--trigger-config`: Path to Build Trigger config file (JSON or YAML format). For more details, see…
- `--region`: The region of the Cloud Build Service to use. Must be set to a supported…
- `--name`: Build trigger name.
- `--service-account`: The service account used for all user-controlled operations including…
- `--repository`: Repository resource (2nd gen) to use, in the format…

Flags: `--branch-pattern`, `--build-config`, `--comment-control`, `--description`, `--dockerfile`, `--dockerfile-dir`, `--dockerfile-image`, `--ignored-files`, `--included-files`, `--inline-config`, `--pull-request-pattern`, `--require-approval`, `--substitutions`, `--tag-pattern`

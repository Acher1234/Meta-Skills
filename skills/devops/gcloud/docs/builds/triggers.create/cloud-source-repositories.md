# `gcloud builds triggers create`

Create build triggers for Google Cloud Build. Back to [triggers.create](../triggers.create.md).

### `cloud-source-repositories`  ⚠️ write

Create a build trigger from a Cloud Source Repository.

```bash
gcloud builds triggers create cloud-source-repositories (--trigger-config)
gcloud builds triggers create cloud-source-repositories --name="my-trigger" --service-account="projects/my-project/serviceAccounts/my-byosa@my-project.iam.gserviceaccount.com" --repo="my-repo" --branch-pattern=".*" --build-config="cloudbuild.yaml"
```

- `--trigger-config`: Path to Build Trigger config file (JSON or YAML format). For more details, see…
- `--region`: The region of the Cloud Build Service to use. Must be set to a supported…
- `--name`: Build trigger name.
- `--service-account`: The service account used for all user-controlled operations including…
- `--repo`: ID of the repo or fully qualified identifier for the repo. To set the `repo`…

Flags: `--branch-pattern`, `--build-config`, `--description`, `--dockerfile`, `--dockerfile-dir`, `--dockerfile-image`, `--ignored-files`, `--included-files`, `--inline-config`, `--require-approval`, `--substitutions`, `--tag-pattern`

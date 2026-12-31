# `gcloud builds triggers create`

Create build triggers for Google Cloud Build. Back to [triggers.create](../triggers.create.md).

### `webhook`  ⚠️ write

Create a build trigger with a Webhook trigger event.

```bash
gcloud builds triggers create webhook (--trigger-config)
gcloud builds triggers create webhook --name=my-webhook-trigger --service-account="projects/my-project/serviceAccounts/my-byosa@my-project.iam.gserviceaccount.com" --secret=projects/my-project/secrets/my-secret/versions/2 --repo=https://www.github.com/owner/repo --repo-type=GITHUB --branch=my-branch
gcloud builds triggers create webhook --name=my-webhook-trigger --service-account="projects/my-project/serviceAccounts/my-byosa@my-project.iam.gserviceaccount.com" --secret=projects/my-project/secrets/my-secret/versions/2 --branch=my-branch --repository=projects/my-proj/locations/us-west1/connections/my-conn/repositories/my-repo
```

- `--trigger-config`: Path to Build Trigger config file (JSON or YAML format). For more details, see…
- `--region`: The region of the Cloud Build Service to use. Must be set to a supported…
- `--name`: Build trigger name.
- `--service-account`: The service account used for all user-controlled operations including…
- `--secret`: The full path of the secret version required to validate webhook requests…

Flags: `--branch`, `--build-config`, `--description`, `--dockerfile`, `--dockerfile-dir`, `--dockerfile-image`, `--github-enterprise-config`, `--inline-config`, `--repo`, `--repo-type`, `--repository`, `--require-approval`, `--subscription-filter`, `--substitutions`, `--tag`

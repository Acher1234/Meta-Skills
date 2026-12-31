# `gcloud builds triggers create`

Create build triggers for Google Cloud Build. Back to [triggers.create](../triggers.create.md).

### `manual`  ⚠️ write

Create a build trigger with a manual trigger event.

```bash
gcloud builds triggers create manual (--trigger-config)
gcloud builds triggers create manual --name=my-manual-trigger --build-config=cloudbuild.yaml --repo=https://www.github.com/owner/repo --repo-type=GITHUB --branch=my-branch
gcloud builds triggers create manual --name=my-manual-trigger --build-config=cloudbuild.yaml --repository=projects/my-proj/locations/us-west1/connections/my-conn/repositories/my-repo --branch=my-branch
```

- `--trigger-config`: Path to Build Trigger config file (JSON or YAML format). For more details, see…
- `--region`: The region of the Cloud Build Service to use. Must be set to a supported…
- `--name`: Build trigger name.
- `--build-config`: Path to a YAML or JSON file containing the build configuration in the…
- `--repo`: URI of the repository (1st gen). Currently only HTTP URIs for GitHub and Cloud…

Flags: `--branch`, `--description`, `--dockerfile`, `--dockerfile-dir`, `--dockerfile-image`, `--github-enterprise-config`, `--inline-config`, `--repo-type`, `--repository`, `--require-approval`, `--service-account`, `--substitutions`, `--tag`

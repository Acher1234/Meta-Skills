# `gcloud builds triggers create`

Create build triggers for Google Cloud Build. Back to [triggers.create](../triggers.create.md).

### `pubsub`  ⚠️ write

Create a build trigger with a Pub/Sub trigger event.

```bash
gcloud builds triggers create pubsub (--trigger-config)
gcloud builds triggers create pubsub --name=my-pubsub-trigger --service-account="projects/my-project/serviceAccounts/my-byosa@my-project.iam.gserviceaccount.com" --topic=projects/my-project/topics/my-topic --repo=https://www.github.com/owner/repo --repo-type=GITHUB --branch=my-branch
gcloud builds triggers create pubsub --name=my-pubsub-trigger --service-account="projects/my-project/serviceAccounts/my-byosa@my-project.iam.gserviceaccount.com" --repository=projects/my-proj/locations/us-west1/connections/my-conn/repositories/my-repo --branch=my-branch
```

- `--trigger-config`: Path to Build Trigger config file (JSON or YAML format). For more details, see…
- `--region`: The region of the Cloud Build Service to use. Must be set to a supported…
- `--name`: Build trigger name.
- `--service-account`: The service account used for all user-controlled operations including…
- `--topic`: The topic to which this trigger should subscribe.

Flags: `--branch`, `--build-config`, `--description`, `--dockerfile`, `--dockerfile-dir`, `--dockerfile-image`, `--github-enterprise-config`, `--inline-config`, `--repo`, `--repo-type`, `--repository`, `--require-approval`, `--subscription-filter`, `--substitutions`, `--tag`

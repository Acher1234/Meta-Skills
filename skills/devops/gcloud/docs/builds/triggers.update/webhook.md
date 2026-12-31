# `gcloud builds triggers update`

Update Triggers in Google Cloud Build. Back to [triggers.update](../triggers.update.md).

### `webhook`  ⚠️ write

Update a Webhook trigger used by Cloud Build.

```bash
gcloud builds triggers update webhook TRIGGER (--trigger-config)
gcloud builds triggers update webhook my-webhook-trigger --source-to-build-branch=my-branch
gcloud builds triggers update webhook my-webhook-trigger --secret=projects/my-project/secrets/my-secret/versions/2
```

- `--trigger-config`: Path to Build Trigger config file (JSON or YAML format). For more details, see…
- `--region`: The Cloud location for the trigger. To set the `region` attribute: * provide…
- `--source-to-build-branch`: Branch to build.
- `--secret`: The full path of the secret version required to validate webhook requests…

Flags: `--description`, `--dockerfile`, `--dockerfile-dir`, `--dockerfile-image`, `--git-file-source-branch`, `--git-file-source-github-enterprise-config`, `--git-file-source-path`, `--git-file-source-repo-type`, `--git-file-source-tag`, `--git-file-source-uri`, `--inline-config`, `--require-approval`, `--service-account`, `--source-to-build-github-enterprise-config`, `--source-to-build-repo-type`, `--source-to-build-tag`, `--source-to-build-uri`, `--subscription-filter` (+3 more: `--help`)

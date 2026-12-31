# `gcloud run`

Manage your Cloud Run applications. Back to [index](index.md).

### `deploy`  ⚠️ write

Create or update a Cloud Run service.

```bash
gcloud run deploy [SERVICE]
gcloud run deploy my-backend --image=us-docker.pkg.dev/project/image
gcloud run deploy --image=us-docker.pkg.dev/project/image
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…
- `--image`: Name of the container image to deploy (e.g.…

Flags: `--allow-unauthenticated`, `--args`, `--async`, `--automatic-updates`, `--base-image`, `--binary-authorization`, `--breakglass`, `--build-env-vars-file`, `--build-service-account`, `--build-worker-pool`, `--command`, `--concurrency`, `--container`, `--cpu`, `--cpu-boost`, `--cpu-throttling`, `--default-url`, `--depends-on`, `--deploy-health-check`, `--description` (+82 more: `--help`)

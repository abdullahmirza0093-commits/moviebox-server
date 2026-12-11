# Deploy on Vercel (free plan)

This repo is a fork of [faisaljs/Moviebox-API](https://github.com/faisaljs/Moviebox-API) (MIT). The only additions are `api/index.py` (a Mangum wrapper) and `vercel.json`, so the same FastAPI app runs as a Vercel serverless function.

## Steps

1. Open [vercel.com](https://vercel.com) and sign in with GitHub.
2. Add New -> Project.
3. Pick this repository (`moviebox-server`).
4. Framework preset: **Other**. Leave the root directory as the repo root.
5. Deploy.
6. Open `https://<your-project>.vercel.app/health`. You want `"status":"ok"`.

## Use it in the app

Paste `https://<your-project>.vercel.app` as the server address in the app settings.

## Notes and limits

- The free Hobby plan gives about 100 GB of traffic a month and a 60 s limit per request. This API only returns JSON and stream URLs, so traffic stays tiny.
- The first request after an idle period is slow (cold start, a few seconds). Later calls are fast.
- Do not route video through this server (`/api/stream/{id}/proxy`). Play the returned stream URLs directly, or the traffic allowance runs out. Cloudflare-style video bans do not apply to Vercel, but your 100 GB does.
- Nothing is stored on the server. No database, no files, no cleanup needed.
- Upstream is a third party's private API. If it changes, the app fails until this API is updated.

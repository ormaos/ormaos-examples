# ormaos-demo-proxy

The Cloudflare Worker that serves the pages of this repository under ormaos.com. [`index.js`](index.js) is its whole source: no dependencies, no bindings, no build step.

## What it does

The pages in [`docs/`](../../docs) are published as the Cloudflare Pages project `ormaos-demo`, at `ormaos-demo.pages.dev`. The home page of ormaos.com is built from a private repository that predates the event and is not part of this project; this Worker is the only part of it written for the project. It runs on two routes of the `ormaos.com` zone and passes each request to the Pages project, so that the pages have an address under ormaos.com.

| Request | What is served |
|---|---|
| `ormaos.com/demo/x` | the project's `/x` (`docs/x`) |
| `ormaos.com/benchmarks/x` | the project's `/benchmarks/x` (`docs/benchmarks/x`) |
| `ormaos.com/benchmarks.md` | the project's `/benchmarks.md` |
| `ormaos.com/demo`, `ormaos.com/benchmarks` | `301` to the same path with `/` at the end, because the pages name their files with relative paths |
| any method but `GET` and `HEAD` | `405` |
| a path that only starts with the same letters (`/demonstration`) | passed on to the site, unchanged |

Of the visitor's request it passes on the path, the query and five headers (`accept`, `accept-encoding`, `if-none-match`, `if-modified-since`, `range`): no cookies and no address. A redirect of the Pages project to a path stays under `/demo`. Every response gets the five security headers that the home page sends with its own pages (in the comments of the source, "the site" is that home page and `public/_headers` is where it sets them). It stores nothing and logs nothing.

## The routes

- `ormaos.com/demo*`
- `ormaos.com/benchmarks*`

## How it is deployed

By hand, with [Wrangler](https://developers.cloudflare.com/workers/wrangler/), signed in to the Cloudflare account that holds the `ormaos.com` zone. A push to this repository does not deploy it; a push to `main` deploys only the pages (see [`docs/README.md`](../../docs/README.md)).

```bash
npx wrangler deploy deploy/ormaos-demo-proxy/index.js --name ormaos-demo-proxy \
  --compatibility-date 2026-09-09 --route "ormaos.com/demo*" \
  --route "ormaos.com/benchmarks*" --workers-dev false
```

To check what is deployed:

```bash
curl -s -o /dev/null -w "%{http_code} %{redirect_url}\n" https://ormaos.com/demo        # 301 https://ormaos.com/demo/
curl -s -o /dev/null -w "%{http_code}\n" -X POST https://ormaos.com/demo/               # 405
curl -s https://ormaos.com/demo/ | sha256sum; sha256sum docs/index.html                  # the same sum
```

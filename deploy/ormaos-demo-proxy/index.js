// ormaos.com/demo and ormaos.com/benchmarks: pages that live in another
// repository (ormaos/ormaos-examples, folder docs/) and are published as the
// Cloudflare Pages project ormaos-demo. This Worker runs on the routes
// ormaos.com/demo* and ormaos.com/benchmarks* and passes each request to that
// project; it stores nothing and logs nothing.
//
// It is a Worker of its own, not part of the site's Worker: `wrangler deploy`
// at the repository root does not touch it. README.md says how it is deployed.

const PAGES = "https://ormaos-demo.pages.dev";

// /demo/x is the project's /x. /benchmarks/x is the project's /benchmarks/x,
// and /benchmarks.md its /benchmarks.md.
const MOUNTS = [
  { prefix: "/demo", strip: true, files: [] },
  { prefix: "/benchmarks", strip: false, files: ["/benchmarks.md"] },
];

// The same five headers public/_headers sends with every page of the site.
const SECURITY_HEADERS = {
  "Strict-Transport-Security": "max-age=31536000",
  "X-Content-Type-Options": "nosniff",
  "Referrer-Policy": "strict-origin-when-cross-origin",
  "X-Frame-Options": "DENY",
  "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
};

// What a static file server needs from the visitor's request, and no more:
// no cookies, no address.
const PASSED = ["accept", "accept-encoding", "if-none-match", "if-modified-since", "range"];

export default {
  async fetch(request) {
    const url = new URL(request.url);

    // A route also matches paths that only start with the same letters
    // (/demonstration): those belong to the site.
    const mount = MOUNTS.find(
      (m) => url.pathname === m.prefix || url.pathname.startsWith(m.prefix + "/") || m.files.includes(url.pathname),
    );
    if (!mount) {
      return fetch(request);
    }

    // The pages name their files with relative paths, so they have to be
    // read from the folder: /demo -> /demo/.
    if (url.pathname === mount.prefix) {
      return new Response(null, {
        status: 301,
        headers: { Location: mount.prefix + "/" + url.search, ...SECURITY_HEADERS },
      });
    }

    if (request.method !== "GET" && request.method !== "HEAD") {
      return new Response("Method Not Allowed\n", {
        status: 405,
        headers: { Allow: "GET, HEAD", ...SECURITY_HEADERS },
      });
    }

    const headers = new Headers();
    for (const name of PASSED) {
      const value = request.headers.get(name);
      if (value) headers.set(name, value);
    }

    const path = mount.strip ? url.pathname.slice(mount.prefix.length) : url.pathname;
    const upstream = await fetch(PAGES + path + url.search, {
      method: request.method,
      headers,
      redirect: "manual",
    });

    const response = new Response(upstream.body, upstream);
    // Pages redirects /index.html to /: keep such a redirect under /demo.
    const location = response.headers.get("Location");
    if (mount.strip && location && location.startsWith("/")) {
      response.headers.set("Location", mount.prefix + location);
    }
    for (const [name, value] of Object.entries(SECURITY_HEADERS)) {
      response.headers.set(name, value);
    }
    return response;
  },
};

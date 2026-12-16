# 1. Executive Summary

## 1.1 Project Overview

One Express application serves two plain-text greetings. `server.js` answers `GET /` with `Hello, World!` and `GET /good-evening` with `Good evening`, both at status 200, `Content-Type: text/plain`, a single trailing newline, listening on port 3000. `package.json` declares `express` and nothing else. Any HTTP client may consume the endpoints; any engineer runs them with Node. No data store, credential, build step or rendered interface is involved, and the pre-existing `index.js` is untouched.

## 1.2 Completion Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Completion — 56% Complete
    "Completed Work (14h)" : 14
    "Remaining Work (11h)" : 11
```

| Metric | Hours |
|--------|-------|
| Total Hours | 25 |
| Completed Hours (Baseline: Human with agentic-assist) | 14 |
| Remaining Hours | 11 |

14 ÷ (14 + 11) = **56% complete**. Both endpoints, the manifest and their contracts account for the 14 completed hours. The 11 remaining hours are path-to-production work the request excluded: packaging, documentation currency, dependency review and pinning, port strategy, a regression guard.

## 1.3 Key Accomplishments

- ✅ `GET /good-evening` returns 200 with a byte-exact 13-byte `Good evening\n` body as `text/plain`, no charset.
- ✅ `GET /` returns 200 with a byte-exact 14-byte `Hello, World!\n` body of the same media type.
- ✅ Only those two routes exist; every other path and method returns the default 404 and discloses nothing.
- ✅ `express` is the sole dependency, resolves from the manifest and boots from a clean install.
- ✅ The listener is the literal `app.listen(3000)`; no environment value moves it, and stop releases the port.
- ✅ Bodies stay byte-identical under injection, traversal, CRLF and oversized payloads and 20-way concurrency.
- ✅ `index.js` and `README.md` are byte-identical to before; `node index.js` prints its exact line.
- ✅ The manifest holds only `name`, `version`, `dependencies`; no lockfile, test, `.gitignore` or doc change.

## 1.4 Critical Unresolved Issues

**7 of 25 scoped items are open**: one delivery requirement is met in part, six are path-to-production work outside the change.

| Issue | Impact | Owner | ETA |
|-------|--------|-------|-----|
| No container, service unit or restart policy; the service starts by hand | A crash or port collision leaves the endpoints down | Platform engineer | 1 day |
| Repository documentation still describes a zero-dependency tree and advises against `npm install` | A reader following it cannot start the server | Repository owner | 2 hours |
| `express ^5.0.0` has had no advisory/CVE review | Supply-chain posture of the one dependency is unassessed | Security reviewer | 2 hours |
| No lockfile, so the range resolves afresh on each machine | Installs are not reproducible across hosts | Repository owner | 2 hours |
| Port 3000 is a literal and binds every interface | One instance per host; the port cannot move without a code change | Platform engineer | 3 hours |
| No automated regression guard for the two contracts | The next handler edit must be re-verified by hand | Application developer | 2 hours |
| The two files sit in two commits rather than one | History granularity only; tree and diff unaffected | Repository owner | 30 minutes |

## 1.5 Access Issues

No access issues identified. The one dependency installs from the local npm cache without a registry credential, the endpoints serve anonymous requests, and no file reads a database, secret or third-party API; the nine supplied environment values are referenced by nothing.

## 1.6 Recommended Next Steps

1. [High] Package the service: install step, restart policy and a readiness check on port 3000.
2. [Medium] Rewrite or retire the repository documentation to describe the routes, manifest and install.
3. [Medium] Review `express` advisories; decide whether to pin the dependency and commit a lockfile.
4. [Low] Decide the port and bind strategy if the service must run more than once per host.
5. [Low] Add a smoke check for both contracts so no future edit silently adds a charset.

# 2. Project Hours Breakdown

## 2.1 Completed Work Detail

| Component | Hours | Description |
|-----------|-------|-------------|
| Express greeting routes (`server.js`) | 3.0 | One application instance, two `app.get` handlers that write status 200 and `Content-Type: text/plain` themselves and end the response with a literal body, and the listener on port 3000 in five single-statement lines |
| Manifest and dependency resolution (`package.json`) | 1.5 | Three-field manifest declaring `express ^5.0.0` only, install that leaves no lockfile, and resolution proven from the checkout rather than a global path |
| Contract conformance verification | 4.0 | Status, media type with no charset, byte-exact 14- and 13-byte bodies, complete header set, method surface, route set and 404 behaviour, content negotiation, concurrency and idempotency |
| Listener, literal port and lifecycle verification | 2.0 | Literal-port bind, immunity to eight environment variable names, single listening socket, silent startup, clean stop with port release, restarts, foreign-working-directory boot |
| Security and data-leak verification | 2.0 | Injection, traversal, XSS and CRLF payloads across path, query, header and body; source disclosure probes; secret and environment-value leakage scan; session surface check |
| Continuity and whole-package gate | 1.5 | `index.js` still prints its exact 18-byte line, `README.md` unchanged, syntax gate across both code files |
| **Total** | **14.0** | Matches Completed Hours in Section 1.2 |

## 2.2 Remaining Work Detail

| Category | Hours | Priority |
|----------|-------|----------|
| Deployment packaging and process supervision | 4.0 | High |
| Repository documentation reconciliation | 1.5 | Medium |
| Dependency advisory review for `express ^5.0.0` | 1.0 | Medium |
| Reproducible-install decision (lockfile or pinning) | 1.0 | Medium |
| Port and bind-address strategy for shared hosts | 1.5 | Low |
| Regression guard for future handler changes | 1.5 | Low |
| Delivery-history squash (two commits into one) | 0.5 | Low |
| **Total** | **11.0** | Matches Remaining Hours in Section 1.2 and the Section 7 chart |

Completed 14.0 + remaining 11.0 = 25.0 total hours. Every row traces to a scoped requirement or a path-to-production need: the four verification rows and the two implementation rows to the delivered endpoints and manifest, and each remaining row to a divergence or deployment gap recorded in Sections 5.2 and 6.

# 3. Test Results

No automated test framework is configured, and the request forbade adding one. Every figure below comes from a check executed by hand against the running service and its files. **64 checks were executed, 64 passed, 0 failed.**

| Area / Category | Framework | Tests | Passed | Failed | Coverage | What This Proves |
|-----------------|-----------|-------|--------|--------|----------|------------------|
| Build and syntax gate | Node CLI (`node --check`, `node index.js`) | 5 | 5 | 0 | n/a — no coverage tooling | Both code files parse, `index.js` still prints its exact 18-byte line, and it writes nothing to stderr |
| `GET /` response contract | curl + `cmp` | 10 | 10 | 0 | n/a | Status 200, `Content-Type: text/plain` with no charset, and a body of exactly 14 bytes that matches `Hello, World!\n` byte for byte |
| `GET /good-evening` response contract | curl + `cmp` | 8 | 8 | 0 | n/a | Status 200, the same exact media type, and a body of exactly 13 bytes matching `Good evening\n` |
| Route set and 404 handling | curl | 11 | 11 | 0 | n/a | Only `/` and `/good-evening` carry content; eight other paths, a traversal attempt and the default error page disclose no manifest content or stack trace |
| Method surface | curl | 5 | 5 | 0 | n/a | GET and HEAD serve the contracts, `OPTIONS` advertises `Allow: GET, HEAD` only, and POST, PUT and DELETE fall to the default 404 |
| Listener, literal port and lifecycle | curl + `/proc` socket state | 8 | 8 | 0 | n/a | The port is the fixed literal 3000, no environment value relocates it, startup writes nothing, and stop releases the socket |
| Payload and concurrency probes | curl + `xargs` | 11 | 11 | 0 | n/a | Bodies stay byte-identical under XSS, SQL-injection, traversal and CRLF payloads, no response header is injected, and 20 parallel requests return identical bytes |
| Manifest and tree integrity | Node + git | 6 | 6 | 0 | n/a | Three manifest fields, one dependency at `^5.0.0`, no lockfile at the root, and all four tracked code files unmodified |

**Not Covered.** These are the capabilities that exist but are exercised by no test, and what a reviewer should check before release:

- **Repeatability.** No automated suite, runner or CI job exists, so none of the 64 checks above can be replayed by a single command; the next change to `server.js` has to be re-verified against a live process, as these were.
- **Deployment packaging.** No container image, service unit, proxy configuration or CI workflow exists, so packaging, restart-on-failure, TLS termination and readiness-gating are unexercised.
- **Multiple instances.** Operation behind a load balancer or a second instance on the same host is unexercised; a second binder on port 3000 fails with `EADDRINUSE` by design.
- **Sustained load.** Only short bursts were driven (20 parallel requests, 100 alternating requests); no soak test or memory-growth profile was run.
- **The nine supplied environment values.** Nothing in the codebase reads them, so there is nothing to exercise; they neither configure nor affect the service.
- **Dependency advisories.** No CVE or advisory status has been established for `express 5.3.0`, the only installed package.
- **Handler-form change.** No guard catches a future simplification of the two handlers to `res.send`, which would silently turn the media type into `text/plain; charset=utf-8`.

# 4. Runtime Validation & UI Verification

Every line below was driven against a live `node server.js` process on port 3000, and the browser checks ran in headless Chrome against that same process. The observations are what the service returned, not what the code implies.

- ✅ **Startup and shutdown** — `node server.js` binds port 3000, writes zero bytes to stdout and stderr, answers the first request with 200, and releases the socket on stop (curl refuses immediately afterwards).
- ✅ **`GET /`** — 200, `Content-Type: text/plain` (no charset), 14 bytes matching `Hello, World!\n` under `cmp`; Chrome renders one line, `Hello, World!`, in a single `<pre>` with zero console messages.
- ✅ **`GET /good-evening`** — 200, the same exact media type, 13 bytes matching `Good evening\n`; Chrome renders `Good evening` with zero console messages.
- ✅ **Route set** — eight further paths (`/foo`, `/index.html`, `/server.js`, `/package.json`, `/admin`, `/good-evening/x`, `/goodevening`, `/.env`) plus a traversal target return the framework's default 404 page with no file content and no stack trace; Chrome shows `Cannot GET /foo`, not its own error page.
- ✅ **Method surface** — HEAD returns headers only, `OPTIONS` returns `Allow: GET, HEAD`, and POST, PUT and DELETE return the default 404 rather than a 405.
- ✅ **Dependency integration** — `express 5.3.0` resolves from `node_modules` inside the checkout; the manifest-based install left the manifest byte-identical and created no lockfile.
- ✅ **Port isolation** — with `PORT=3999` exported the process still answered on its own port and opened nothing on 3999; one listening socket existed in `/proc/net/tcp6` for the life of the process.
- ✅ **Adversarial input** — XSS, SQL-injection, traversal and CRLF payloads in the query string left the body byte-identical and produced no injected response header.
- ✅ **Concurrency** — 20 parallel requests returned 200 with one identical body hash; the process log stayed at zero bytes.
- ⚠ **Browser media-type handling** — `text/plain` carries no charset parameter, so Chrome reports `document.characterSet = windows-1252`; the ASCII greetings render correctly, but a future non-ASCII body would mojibake.

**Never exercised at runtime:** the deployment path (no container, service unit, proxy or CI exists), TLS termination, multi-instance or load-balanced operation behind the fixed port, sustained load profiles, the nine environment values supplied to the project (no file reads them), and the advisory status of the single installed dependency.

# 5. Compliance & Quality Review

## 5.1 Compliance Matrix

| Deliverable | Benchmark | Status | Evidence |
|-------------|-----------|--------|----------|
| Express application carried by `server.js` alone | Application code confined to the one file the request names | ✅ Pass | `server.js:1-5` holds the only route registrations and the only listener in the tree |
| `GET /` contract | 200, `text/plain`, byte-exact `Hello, World!\n` | ✅ Pass | `server.js:3`; 10 executed checks including `cmp` against the reference bytes |
| `GET /good-evening` contract | 200, `text/plain`, byte-exact `Good evening\n` | ✅ Pass | `server.js:4`; 8 executed checks including `cmp` |
| Media-type exactness | `Content-Type: text/plain` with no charset parameter | ✅ Pass | Header written by the handler (`writeHead(...).end(...)`, no `res.send`); header line inspected on the wire |
| Sole dependency declared and resolvable | One dependency, resolving from the checkout | ✅ Pass | `package.json:4-6` ↔ `server.js:1`; `express 5.3.0` resolved from `node_modules`; clean-install boot |
| Manifest minimality | `name`, `version`, `dependencies` only | ✅ Pass | Three keys, 15 other npm fields absent |
| Minimal, line-compact change | Smallest diff in the existing one-statement-per-line style | ✅ Pass | 12 insertions, 0 deletions; five statements on five lines, 298 bytes |
| No lockfile | None created or committed | ✅ Pass | No lockfile name exists at the root or in the index; manifest-based install creates none |
| No tests, documentation or `.gitignore` added | Request's exclusion list | ✅ Pass | No test file, runner, script key or documentation edit exists |
| No handler, configuration or hardening added | Request's exclusion list | ✅ Pass | No 404/error handler, middleware, logging, validation or `process.env` read exists |
| Reference continuity | `index.js` and `README.md` byte-identical | ✅ Pass | Blobs `224a5bfc…` and `0f02289c…` match the previous state; `node index.js` output unchanged |
| Delivery history | Both files in one commit, nothing else in it | ⚠ Partial | Two single-file commits instead of one; neither carries another path, and the combined diff is identical |

## 5.2 AAP & Rule Divergences and Gaps

| What the AAP/Rule Required | What Was Delivered Instead | Why It Diverged | Impact | Remediation |
|----------------------------|----------------------------|-----------------|--------|-------------|
| The plan states the two files are "committed together" and that nothing else enters the commit | Two single-file commits: `4867f52` for `package.json`, `61d9f28` for `server.js`, nothing else in either | Each file was committed as it was finished rather than as one batch; no file content differs from a combined commit | History granularity only; the delivered tree and the 12-insertion diff are what one commit would carry | Squash the two commits if the branch requires one commit per change (0.5 hours) |
| Documentation currency: the repository's documentation should describe the code it ships with | The existing documentation still states "zero dependencies … no manifest, lockfile or `node_modules`" and tells readers not to run `npm install` | Sanctioned — the request forbids creating or modifying `README.md`, `.gitignore` or any other documentation file, so the file was deliberately left byte-identical | A reader following it will not install `express`, and `server.js` will fail to load | Rewrite or retire the document outside this change (1.5 hours) |
| An automated regression guard for the delivered behaviour | No test file, runner or CI job; the contracts were verified by hand against a live process | Sanctioned — the request forbids creating a test suite or test files | The next edit to either handler has no automated protection, and a switch to `res.send` would silently add a charset | Add a smoke check for both contracts if the service is retained (1.5 hours) |
| Reproducible dependency resolution | No lockfile: `express ^5.0.0` is resolved afresh on every install | Sanctioned — the request forbids creating or committing a lockfile | Two machines can install different express 5.x versions with no record of the difference | Adopt a lockfile or explicit pinning once the contract allows it (1 hour) |
| A configurable, deployment-ready listener | `app.listen(3000)` with a literal port, no host argument and no environment configuration; it binds every interface | Sanctioned — the plan fixes the literal port and the request forbids environment-variable configuration and unrequested hardening | One instance per host, the port cannot be relocated, and the service is reachable on every interface | Parameterise port and bind address, or front the service with a proxy, as a deployment decision (1.5 hours) |

**Delivery history.** The request's plan describes both files landing in one commit; they landed as two, one per file, twelve lines in total and no other path in either. Nothing in the code differs from what a single commit would carry, so the impact is confined to how the history reads. Anyone auditing the plan's wording literally should know the tree is exact and only the grouping differs; squashing is a history operation, not a code change, and can be skipped if the branch's commit shape does not matter.

**Documentation currency.** `blitzy/documentation/Project Guide - 8638c1b9-e61e-4685-a9e6-2f3f02f38e04.md` was written for the earlier delivery of `index.js` and still asserts a zero-dependency tree with no manifest and no routes, and its setup section explicitly says not to run `npm install`. The package manifest and both routes now contradict it. The request forbids touching documentation, so the file was correctly left alone; the cost is that the repository's own guidance would stop a newcomer from installing the one dependency the server needs. A human should rewrite it to describe `server.js`, the two routes and the install step, or retire it in favour of the repository README.

**Regression guard.** The two handlers are five lines with no input, no branch and no failure path, which is precisely why they were verifiable by hand in one session. That same brevity makes an accidental change easy and invisible: replacing `res.writeHead(200, { 'Content-Type': 'text/plain' }).end(body)` with `res.send(body)` is a one-line "simplification" that would turn the media type into `text/plain; charset=utf-8` and break a contract that two client-visible requirements depend on. The request forbids adding tests, so no guard exists; a maintainer deciding this service will outlive the demo should add a smoke check that asserts status, media type and body bytes for both paths before the next edit lands.

**Reproducible installs.** Without a lockfile, `^5.0.0` resolved to `express 5.3.0` here and may resolve differently elsewhere, and a plain `npm install express` also re-saves the declared range, so the manifest itself can drift from what the plan fixed. The request forbids a lockfile, so the exposure is a deliberate property of this change rather than an oversight. The decision a human must make is which pinning mechanism the repository adopts — a committed lockfile or an exact version range — and then to make that the documented install path in every runbook and CI job that follows.

**Port and binding.** The literal `app.listen(3000)` satisfies the plan and the prohibition on environment configuration, and it binds every interface because no host argument is passed. Operationally that means exactly one instance per host, no relocation when the port is taken, and reachability beyond loopback. Neither behaviour is a defect in the delivery; both become deployment decisions the moment the service runs anywhere but a developer's machine, and the fix — a parameterised port and bind address, or a reverse proxy in front — is a deliberate departure from the current contract that a human should authorise.

# 6. Risk Assessment

| Risk | Category | Severity | Probability | Mitigation | Status |
|------|----------|----------|-------------|------------|--------|
| Deployment packaging and supervision absent, so a crash or port collision leaves the endpoints down | Operational | Medium | Possible | Add a container image or service unit with a restart policy and a readiness check on port 3000 | Open |
| `express ^5.0.0` has no advisory or CVE review recorded | Security | Medium | Possible | Review advisories for the installed 5.3.0 and the declared range, then decide a pinning policy | Open |
| No lockfile: each install resolves `^5.0.0` independently and a plain `npm install express` re-saves the range | Technical | Medium | Likely | Commit a lockfile or pin an exact version, and document the manifest-based install command | Open |
| A future "simplification" to `res.send` silently changes the media type to `text/plain; charset=utf-8` | Technical | Medium | Possible | Add a smoke check on status, media type and body bytes for both paths; state the invariant in review | Open |
| Port 3000 is a literal on every interface, so only one instance can run per host and the port cannot move | Operational | Medium | Certain under scaling | Parameterise port and bind address, or place a reverse proxy in front, as a deployment decision | Open |
| No security headers (CSP, HSTS, `X-Frame-Options`, `nosniff`) and `X-Powered-By: Express` on the two 200 responses | Security | Low | Unlikely | Accepted while both bodies are compile-time constants served as `text/plain`; revisit before any route echoes input or serves HTML | Accepted |
| A non-ASCII body would render as mojibake because `text/plain` carries no charset, so browsers decode as windows-1252 | Technical | Low | Unlikely | Keep both bodies ASCII; adding a charset is a contract change, not a patch | Accepted |
| Repository documentation contradicts the code and steers readers away from the install step | Operational | Low | Certain | Rewrite or retire the document so it describes the routes and the install | Open |

# 7. Visual Project Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Hours Breakdown
    "Completed Work (14h)" : 14
    "Remaining Work (11h)" : 11
```

Remaining hours by category (from Section 2.2):

| Category | Hours |
|----------|-------|
| Deployment packaging and process supervision | 4.0 |
| Repository documentation reconciliation | 1.5 |
| Dependency advisory review for `express ^5.0.0` | 1.0 |
| Reproducible-install decision | 1.0 |
| Port and bind-address strategy | 1.5 |
| Regression guard for future handler changes | 1.5 |
| Delivery-history squash | 0.5 |
| **Total** | **11.0** |

# 8. Summary & Recommendations

The repository delivers a complete, working two-route Express greeting service. `server.js` registers `GET /` and `GET /good-evening` on one application instance, answers both at status 200 with `Content-Type: text/plain` and byte-exact bodies of 14 and 13 bytes, and listens on the literal port 3000. `package.json` declares `express ^5.0.0` and nothing else. `index.js` and `README.md` are untouched, and no lockfile, test file, `.gitignore`, handler or piece of hardening the request excluded was introduced. Against the plan's scope the delivery is complete: every route contract, the single dependency, the manifest's three fields and the smallest-diff constraint all hold, verified against a live process rather than by reading the code.

What was exercised, and what it proves: 64 checks were run against the running service, all passing, plus a headless browser pass over both routes and the default 404 page. They covered the syntax gate on both code files, both response contracts down to the byte, the media type with no charset, the full header set, the route set and its default 404 behaviour, the method surface, the literal port's immunity to eight environment variable names, silent startup, clean shutdown with the port released, injection and traversal payloads that leave the bodies untouched, 20-way concurrency with identical bytes, and the continuity of the pre-existing script. Every check passed.

Where the project stands against production: **56% complete on an hours basis** — 14 of 25 hours — with every remaining hour outside the change the request authorised. The six open engineering items are packaging and supervision, documentation that still describes a zero-dependency tree, an advisory review of the single dependency, a reproducible-install policy, a port and bind strategy, and a regression guard; the seventh is a cosmetic history squash. None of them is a defect in the delivered code, and none can be closed without a decision that extends the current contract, which explicitly forbids new files, tests, a lockfile, environment configuration and documentation edits.

The critical path to production is short and sequential: package the process with the documented install step and a restart policy, then decide the port and bind strategy if the service must scale beyond one instance per host, then settle dependency pinning and its advisory review, and finally reconcile the repository documentation so the next reader installs `express` before running the server. The two contracts themselves need no further work; they hold under every input and load pattern exercised.

**Production readiness:** ready as an application, not yet ready as a deployment. Both endpoints are constant-response handlers with no input, no branch and no failure path, so their behaviour is fully characterised and reproducible. What is missing is the operational envelope around them — packaging, supervision, pinning and current documentation — which is where all 11 remaining hours sit. Success metrics for the next milestone: the service starts under supervision with no manual step, both contracts still verify byte-for-byte after any handler edit, a single documented install command reproduces the dependency tree exactly, and the repository documentation matches the three files it describes.

# 9. Development Guide

## 9.1 Prerequisites

| Requirement | Verified version | Notes |
|---|---|---|
| Node.js | v22.24.0 | Any current LTS works; the code uses `require`, arrow functions and `res.writeHead` chaining (Node ≥ 11) |
| npm | 11.21.3 | Only needed to install the single dependency |
| Disk | ~5 MB for the install tree | `node_modules` holds express plus its 64 transitive packages |

No database, cache, queue, container, credential or environment variable is required. The build has no compile step, no transpiler and no linter: the source is what runs.

## 9.2 Project Layout

```
.
├── index.js        pre-existing script: prints "Welcome to Blitzy" and exits
├── server.js       the application: two routes plus the listener on port 3000
├── package.json    manifest: name, version, dependencies.express
└── README.md       repository identifier used as the manifest name
```

## 9.3 Install Dependencies

Run from the repository root. Install from the manifest, which leaves `package.json` byte-identical and creates no lockfile:

```bash
cd <repository-root>
CI=true npm install --no-package-lock
node -p "require('express/package.json').version"   # expect 5.3.0
```

Do not name the package on the command line. `npm install express --no-package-lock` also works, but it re-writes the declared range in `package.json` (observed: `^5.0.0` became `^5.3.0`), so the manifest drifts from what it shipped with. If that happens, restore it with `git checkout -- package.json`.

## 9.4 Start the Service

```bash
cd <repository-root>
node server.js
```

The process binds port 3000 and writes nothing to stdout or stderr; a silent start is the expected result, not a hang. Leave it in the foreground of its own terminal, or run it under a supervisor in production.

To run a second copy beside another instance, copy the file with only the listen port changed — the delivered file keeps its literal port. Run the commands from the repository root and keep the copy in a directory of your own:

```bash
RUN_DIR=$(mktemp -d)
sed "s/listen(3000)/listen(3051)/" server.js > "$RUN_DIR/server_3051.js"
NODE_PATH="$PWD/node_modules" node "$RUN_DIR/server_3051.js"
```

`NODE_PATH` lets that copy resolve `express` from the checkout; a copy placed inside the repository does not need it. Only the port differs from the delivered file, so the two routes behave identically, and the second copy can be stopped without touching the first.

## 9.5 Verify the Deployment

```bash
#1 Both contracts: expect "200 text/plain 14" then "200 text/plain 13"
curl -s -o /dev/null -w '%{http_code} %{content_type} %{size_download}\n' http://127.0.0.1:3000/
curl -s -o /dev/null -w '%{http_code} %{content_type} %{size_download}\n' http://127.0.0.1:3000/good-evening

#2 Bodies byte-exact: both commands print nothing and exit 0
curl -s http://127.0.0.1:3000/ | cmp - <(printf 'Hello, World!\n')
curl -s http://127.0.0.1:3000/good-evening | cmp - <(printf 'Good evening\n')

#3 Header set: expect Content-Type: text/plain with no charset parameter
curl -s -D - -o /dev/null http://127.0.0.1:3000/good-evening

#4 Exactly two routes: expect 404 for the unknown path and for the non-GET method
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:3000/foo
curl -s -o /dev/null -w '%{http_code}\n' -X POST http://127.0.0.1:3000/good-evening

#5 Whole-package gate: syntax plus the pre-existing script's exact output
node --check server.js && node --check index.js && node index.js | cmp - <(printf 'Welcome to Blitzy\n')
```

## 9.6 Troubleshooting

| Symptom | Cause | Resolution |
|---|---|---|
| `Error: Cannot find module 'express'` | Dependencies are not installed in the checkout | Run `CI=true npm install --no-package-lock` from the repository root |
| `Error: listen EADDRINUSE: address already in use :::3000` | Another process owns port 3000; the file has a literal port | Stop the other process, or run the port-adjusted copy shown in 9.4. The trace appears only on the failing process's stderr, never over HTTP |
| `npm test` prints `Missing script: "test"` | The project has no test runner by design | Nothing to fix; verify with the commands in 9.5 instead |
| `ss`, `netstat` or `lsof` reports "command not found" | Those tools are absent on this host image | Confirm the listener with curl, or grep `/proc/net/tcp6` for hex port `0BB8` in state `0A` |
| Response has `Transfer-Encoding: chunked` and no `Content-Length` | Both handlers write the header themselves and end the response, which bypasses `res.send` | Expected. Do not add `Content-Length` or switch to `res.send`; that would also add `charset=utf-8` to the media type |
| Response has `X-Powered-By: Express` | Express default header | Expected and deliberately left in place; suppressing it is the hardening the request excluded |
| `POST /good-evening` returns 404 rather than 405 | No method allow-list or error handler is registered | Expected; only the two GET routes exist |
| Browser shows the body in a monospace page with no charset | `text/plain` carries no charset parameter | Expected; the greetings are ASCII, so they render correctly |
| Port stays occupied after stopping the process | The process is still running | Send `SIGTERM` or `SIGINT` to that process; a clean stop releases port 3000 immediately |

# 10. Appendices

## A. Command Reference

| Purpose | Command |
|---|---|
| Install dependencies from the manifest | `CI=true npm install --no-package-lock` |
| Installed dependency version | `node -p "require('express/package.json').version"` |
| Syntax check without executing | `node --check server.js && node --check index.js` |
| Start the service | `node server.js` |
| Run the pre-existing script | `node index.js` |
| Whole-package gate | `node --check index.js && node index.js \| cmp - <(printf 'Welcome to Blitzy\n') && node --check server.js` |
| Status, media type and size of a route | `curl -s -o /dev/null -w '%{http_code} %{content_type} %{size_download}\n' http://127.0.0.1:3000/good-evening` |
| Byte-exact body check | `curl -s http://127.0.0.1:3000/ \| cmp - <(printf 'Hello, World!\n')` |
| Full header dump | `curl -s -D - -o /dev/null http://127.0.0.1:3000/` |
| Confirm the listening socket without `ss`/`lsof` | `grep -i ':0BB8' /proc/net/tcp6` |

## B. Port Reference

| Port | Owner | Notes |
|---|---|---|
| 3000 | `server.js` (`app.listen(3000)`) | Fixed literal, not configurable; binds `::` (all interfaces); one instance per host |
| Any other port | — | The delivered file opens no other port; a port-adjusted copy is the documented way to run a second instance |

## C. Key File Locations

| Path | Role |
|---|---|
| `server.js` | The Express application: two GET routes and the listener (5 lines) |
| `package.json` | Manifest: `name`, `version`, `dependencies.express` only (7 lines) |
| `index.js` | Pre-existing script printing `Welcome to Blitzy`; unmodified |
| `README.md` | Repository identifier (`# np_1512_01-9828a191`), source of the manifest `name`; unmodified |
| `blitzy/documentation/Project Guide - 8638c1b9-e61e-4685-a9e6-2f3f02f38e04.md` | Pre-existing documentation for an earlier delivery; now stale and unmodified |

## D. Technology Versions

| Component | Version | Source |
|---|---|---|
| Node.js | v22.24.0 | Runtime that executed every check |
| npm | 11.21.3 | Package manager used for the install |
| express | 5.3.0 installed, `^5.0.0` declared | The only runtime dependency |
| curl | 8.18.0 | HTTP client used to verify status, headers and bytes |

## E. Environment Variable Reference

| Variable | Read by the application | Notes |
|---|---|---|
| `PORT`, `HTTP_PORT`, `APP_PORT`, `NODE_PORT`, `EXPRESS_PORT`, `LISTEN_PORT`, `SERVER_PORT`, `NODE_ENV` | No | Setting any of them leaves the listener on 3000; verified with each set alone and all together |
| Nine project-supplied values (database host, host aliases, secrets, test value) | No | No file reads them; they neither configure nor affect the service, and nothing needs provisioning for them |

## F. Developer Tools Guide

| Tool | Use |
|---|---|
| `node` | Run and syntax-check the application; `node -p` reads the manifest and installed versions |
| `curl` | The only HTTP client needed: status, media type, size, header dump and body capture |
| `cmp` / `printf` | Build the expected bytes and compare them with a response body without writing files |
| `git status --porcelain` | Confirm a run changed nothing; only the untracked install tree appears |
| `/proc/net/tcp6` | Socket state where `ss`, `netstat`, `lsof` and `fuser` are not installed — hex `0BB8` is port 3000, state `0A` is LISTEN |

## G. Glossary

| Term | Meaning |
|---|---|
| Byte-exact body | A response body identical to the expected bytes, including the single trailing newline |
| Chunked transfer | HTTP/1.1 streaming with `Transfer-Encoding: chunked` and no `Content-Length`; the default here because the handlers bypass `res.send` |
| Framework default | Behaviour Express supplies with no code of its own: the 404 page, `X-Powered-By`, implicit HEAD, case-insensitive and trailing-slash-tolerant route matching |
| Manifest | `package.json`; here limited to `name`, `version` and `dependencies` |
| Path-to-production work | The operational work needed to run the delivered code in production: packaging, supervision, pinning, current documentation |

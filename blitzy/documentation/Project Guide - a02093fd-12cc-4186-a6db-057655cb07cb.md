# 1. Executive Summary

## 1.1 Project Overview

A two-route Express service: `GET /` answers `Hello, World!` and `GET /good-evening` answers `Good evening`, both `text/plain` on the literal port 3000, with a standalone `index.js` script alongside. This work makes the repository explain itself to a fresh clone — one-line summaries above each handler in `server.js`, a README covering install, run, the route table, configuration, deployment and the file map, and `docs/ENV_SETUP.md` to reproduce the runtime. Its readers are the developers and operators who deploy the service; the impact is that installation, start-up, verification and deployment are documented rather than assumed.

## 1.2 Completion Status

15 hours are complete out of 19 = **79% complete** (15 ÷ (15 + 4)).

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Completion — 79% Complete
    "Completed Work (15h)" : 15
    "Remaining Work (4h)" : 4
```

| Metric | Hours |
|---|---|
| Total Hours | 19 |
| Completed Hours (Baseline: Human with agentic-assist) | 15 |
| Remaining Hours | 4 |

## 1.3 Key Accomplishments

- ✅ A one-line summary above each handler naming the path and the plain-text body it returns (`server.js:3`, `server.js:5`).
- ✅ A README covering requirements, install, run, the route table, configuration, deployment and the file map (`README.md:1-58`).
- ✅ The documented route values hold byte for byte: 14 and 13 bytes, both `200` with `Content-Type: text/plain`.
- ✅ A reproduction guide with six ordered steps naming the prerequisites each needs (`docs/ENV_SETUP.md:15-24`).
- ✅ The "no configuration" claim proven, not assumed: no tracked file reads an environment variable.
- ✅ Deployment facts stated from the checkout: no build step, two commands, one process per host.
- ✅ A fresh clone installs, starts, answers both documented checks and stops as described.
- ✅ Three paths and 86 inserted lines, with `package.json`, `index.js` and the generated guides byte-identical.

## 1.4 Critical Unresolved Issues

Four of the 18 recorded requirements carry an open item: **4 of 18**. None blocks the documents.

| Issue | Impact | Owner | ETA |
|---|---|---|---|
| The documented Node 18+ floor has only been exercised on Node 22.24.0 | The floor rests on `express`'s own `engines` declaration rather than on a measured run, so a Node 18 target is unproven | Platform engineer | 1h |
| Deployment has not been rehearsed on a real target host (registry install, restart, port mapping) | The Deployment section's commands are verified only in the environment used for this delivery; an air-gapped or port-contended host is unproven | Infrastructure engineer | 1.5h |
| The environment's pre-build credential verification was not executed | Nothing confirms the credentials supplied for this environment are valid where they are stored; no code reads them | Credential holder | 0.5h |
| Editorial sign-off of the two documents against a fresh clone has not been recorded | The start-up and stop wording is duplicated by hand across `README.md:20` and `docs/ENV_SETUP.md:17-24`, so divergence is possible on the next edit | Documentation owner | 1h |

## 1.5 Access Issues

| System/Resource | Type of Access | Issue Description | Resolution Status | Owner |
|---|---|---|---|---|
| Credentials supplied for this environment | Secret values for two tokens | The values are not present in this environment and the folder that would hold the private key does not exist, so the pre-build verification could not be run; no tracked file reads either value | Open | Credential holder |
| npm public registry (`registry.npmjs.org`) | Outbound network to a package registry | Required by `npm install` on any host; reachable here, unavailable to an air-gapped target | Verified here; open for air-gapped targets | Platform team |
| Target host with port 3000 free | Host provisioning | No deployment target was available, so the Deployment section's procedure ran only in this environment | Open | Infrastructure engineer |
| Node.js 18.x or 20.x runtime | Alternate runtime | Only Node 22.24.0 is installed, so the documented floor cannot be exercised here | Open | Platform engineer |

## 1.6 Recommended Next Steps

1. **[High]** Run the environment's pre-build credential verification where those credentials are held.
2. **[High]** Exercise the documented floor on a Node 18 LTS runtime and confirm both documented values there.
3. **[Medium]** Rehearse the deployment on a target host: registry install, one process, a restart, the `EADDRINUSE` case.
4. **[Medium]** Sign off both documents against a fresh clone, treating the start-up and stop sentences as a pair.
5. **[Low]** Decide whether installs must be reproducible; a lockfile or an exact pin is a scoped change this delivery does not make.

# 2. Project Hours Breakdown

## 2.1 Completed Work Detail

| Component | Hours | Description |
|---|---|---|
| Handler summaries in `server.js` | 1.5 | One JSDoc line above each of the two request handlers, in the register of the repository's only pre-existing comment (`index.js:1`), stating the path and the plain-text body each returns; the five original lines preserved byte for byte (`server.js:3`, `server.js:5`). |
| Service documentation in `README.md` | 6.5 | Description, Requirements, Install, Run, API table with the two `curl` checks, Configuration, Deployment and Project structure, with every claim traced to `server.js`, `package.json` or `index.js` (`README.md:1-58`). |
| Environment reproduction guide `docs/ENV_SETUP.md` | 4 | Empty variable inventory with its evidence, a four-fact template for any future variable, Runtime, six ordered Steps naming their prerequisites, and what the environment does not provide (`docs/ENV_SETUP.md:1-28`). |
| Cross-document seam and as-written verification | 2 | Replaying both procedures from a fresh clone, checking the two documents word the commands identically and point at each other by the same relative path, auditing the diff against the declared scope, and validating Markdown structure. |
| Secret and machine-state posture | 1 | Confirming that no machine state, no environment value and no encoded form of one appears in any deliverable, and that no start-up logging was added to `server.js`. |
| **Total** | **15** | Completed hours. |

## 2.2 Remaining Work Detail

| Category | Hours | Priority |
|---|---|---|
| Exercise the documented Node.js 18 floor on an 18.x LTS runtime, including install, start, both documented checks and port release | 1 | High |
| Run the environment's pre-build credential verification where those credentials are held (two digest comparisons and a private-key validation) | 0.5 | High |
| Rehearse the deployment on a real target host: registry install, one process with port 3000 free, a restart, and the `EADDRINUSE` case | 1.5 | Medium |
| Editorial sign-off of `README.md` and `docs/ENV_SETUP.md` against a fresh clone, keeping the duplicated start-up and stop sentences in step | 1 | Medium |
| **Total** | **4** | Remaining hours. |

## 2.3 Total Project Hours

Completed 15 hours + Remaining 4 hours = **19 total hours**, giving 15 ÷ 19 = **78.9%, stated as 79% complete**. The same four hours appear in Section 1.2's metrics table, Section 1.4's open items and Section 7's chart; the only work excluded from this arithmetic is the set of changes the scope forbids (committing a lockfile, adding a graceful-shutdown handler, a log line, a test suite or a CI pipeline), each of which is recorded as a risk and a conditional recommendation in Sections 6 and 8 rather than as remaining work.

# 3. Test Results

What was exercised against this project, and the outcome. Every figure below is a check that was executed against the delivered tree: counts are of individual assertions, not of files, and the coverage column states the position this project is in rather than an estimate.

| Area / Category | Framework | Tests | Passed | Failed | Coverage | What This Proves |
|---|---|---|---|---|---|---|
| HTTP route contract — `GET /` and `GET /good-evening` | `curl` inside a private network namespace, with `wc -c`, `od -c` and a 40-request parallel burst | 10 | 10 | 0 | Not applicable — the project ships no coverage tooling and the scope excludes adding it | Both documented bodies, statuses and byte counts are exactly what the API table states, including under concurrency and for `HEAD` |
| Routing and 404 semantics | `curl` | 8 | 8 | 0 | Not applicable | Unmatched paths and writes to either route return the framework's 404, while case and trailing-slash variants still reach the handler as the README says |
| Listener, port and configuration | `curl`, `ss`, starts under `env -i`, under `PORT=4123`, with a `.env` present and on the IPv6 loopback | 12 | 12 | 0 | Not applicable | The port is the literal 3000 on every interface, `PORT`, `HOST` and `.env` contents have no effect, and an empty environment serves both routes |
| Process lifecycle | `timeout`, `ss`, `npm start`, `kill` | 12 | 12 | 0 | Not applicable | Start-up is silent, the foreground command holds the terminal, a second instance fails with `EADDRINUSE`, and stopping releases the port |
| Documented procedure replayed from a fresh clone | `git clone` plus the six documented Steps and the README's `curl` commands | 10 | 10 | 0 | Not applicable | A fresh clone installs, starts, answers both documented checks and stops exactly as both documents describe |
| Parse, dependency and script gates | `node --check`, `npm audit --omit=dev`, `npm run build`/`test`/`lint`, `npm ci` | 7 | 7 | 0 | Not applicable | Both entry points parse, the resolved dependency tree has no known vulnerabilities, and the absence of build, test and lint scripts is confirmed rather than assumed |
| **Total** | | **59** | **59** | **0** | | |

**Not Covered.** These capabilities are delivered but are exercised by no test, and each is worth a human check before release:

- **The documented Node.js 18+ floor.** All 59 checks ran on Node 22.24.0; an 18.x or 20.x runtime was never used, so "Node.js 18 or newer" (`README.md:8`, `docs/ENV_SETUP.md:13`) rests on the floor `express` 5.3.0 declares in its own `engines` field rather than on a measured run.
- **Deployment on a real target host.** The Deployment section's commands (`README.md:44-47`) ran only in the environment used for this delivery; a registry install on another machine, a restart under a process supervisor and a host where port 3000 is already taken were never exercised.
- **The environment's pre-build credential verification.** The digest comparisons and the private-key validation required by the environment instructions for this project were not run, because those values are absent here; no tracked file reads a credential, so the service is unaffected, but nothing confirms the credentials themselves.
- **Any rendered or interactive surface.** There is none to test: both routes return `text/plain` bytes, the repository ships no client-side code, and the only design artefact attached to the project is presentation artwork with no interface. No browser check was performed or is applicable.
- **Authentication, authorization, storage and outbound calls.** The service has none by design, so there is nothing to exercise; a future route that adds any of them would arrive with no test infrastructure to lean on.

Static structure was checked alongside the runtime work rather than counted above: `server.js` parses under `node --check`, both documents carry one H1 with seven and four `##` sections respectively, no fenced code blocks, no tabs, no trailing whitespace and a single terminating newline, and the two documented commands appear in the same wording in both files with no `npm ci`, `npx`, `pm2` or `PORT=` variant anywhere.

# 4. Runtime Validation & UI Verification

Every flow below was driven against the running service, started from a fresh clone in its own loopback namespace so the host's port 3000 was never held. The two ⚠ entries are stated plainly: they were not exercised, and no claim is made for them.

- ✅ **Start-up and listening socket** — `node server.js` prints nothing (0 bytes to stdout, 0 bytes to stderr) and keeps running in the foreground holding the terminal; the only socket is the wildcard `*:3000`, and `http://[::1]:3000/` answers identically to IPv4 loopback.
- ✅ **`GET /`** — `200`, `Content-Type: text/plain` with no charset parameter, body `Hello, World!` plus a newline, 14 bytes; framing is chunked with chunk size `e`, and no `Content-Length` header is emitted.
- ✅ **`GET /good-evening`** — `200`, `text/plain`, body `Good evening` plus a newline, 13 bytes; the header set matches the root route exactly.
- ✅ **Unmatched routes, writes and other methods** — `/nope` and `/good-evening/x` return `404`; `POST` to either route returns `404`; `PUT`, `PATCH`, `DELETE` and `TRACE` return `404`; `OPTIONS` answers `200` with `Allow: GET, HEAD` and `HEAD` answers `200` with no body.
- ✅ **Case and trailing-slash matching** — `/Good-Evening/`, `/GOOD-EVENING` and `/good-evening/` all reach the evening handler with the documented 13-byte body, which is what `README.md:36` states.
- ✅ **Documented procedure from a fresh clone** — install adds 65 packages and writes an untracked `package-lock.json`; the six Steps run in order; the guide's own format string prints `200 text/plain 14` then `200 text/plain 13`; stopping leaves zero listeners and a refused connection.
- ✅ **Second entry point and the npm start path** — `node index.js` prints `Welcome to Blitzy`, exits 0 and opens no listener; `npm start` serves both documented values through npm's default start script, since `package.json` declares no `scripts` block.
- ✅ **Configuration inertness** — the service serves both routes under `env -i PATH=/usr/bin:/bin`, under `PORT=4123` (still `*:3000`, nothing on 4123) and with `.env` content present, which is the "there is none" claim in `README.md:38-40` and `docs/ENV_SETUP.md:5-9`.
- ⚠ **Node.js 18 runtime** — never exercised; every run used Node 22.24.0, so the documented floor is unproven on the version it names.
- ⚠ **Deployment on a target host** — never exercised beyond this environment: no registry install on another machine, no restart under a supervisor, no host where port 3000 is already in use.

Never exercised at runtime, beyond the two marked above: the environment's pre-build credential verification, whose values are absent here and which no tracked file reads; and any rendered surface, because both routes return plain text and the repository ships no client-side code. The evidence for every line above is terminal output — `curl` status, media type and byte counts, `ss` listener state, and process exit codes.

# 5. Compliance & Quality Review

## 5.1 Compliance Matrix

Each row states where the deliverable stands now, not the path it took to get there.

| # | Deliverable | Benchmark | Status | Progress |
|---|---|---|---|---|
| 1 | One JSDoc summary line above each request handler (`server.js:3`, `server.js:5`) | Documented code — every handler explains itself | Passed | ██████████ 2 of 2 handlers |
| 2 | Each summary names the path answered and the plain-text body returned | Completeness — a reader need not parse the handler | Passed | ██████████ 2 of 2 summaries |
| 3 | README states how to install and run the service | Reproducibility — a fresh clone can start the service | Passed | ██████████ |
| 4 | README covers setup, API documentation and deployment | Completeness — the three requested sections with content | Passed | ██████████ 3 of 3 sections |
| 5 | Inline explanation by two comment lines plus one structure table; no second comment class | Minimality — one mechanism per fact | Passed | ██████████ 0 other comment classes |
| 6 | `docs/ENV_SETUP.md` reproduces the runtime in ordered steps | Reproducibility — a new developer reaches a working service | Passed | ██████████ 6 of 6 steps replayed |
| 7 | No logic, signature, side-effect or dependency change to either source file | Backward compatibility — public contract unchanged | Passed | ██████████ |
| 8 | Rule 1 "Make minimal changes" | Scope discipline — confined, isolated, no opportunistic refactor | Passed | ██████████ 3 paths, 86 inserted lines, 0 deleted |
| 9 | Every documented claim traces to the checkout | Accuracy — no statement from convention | Passed | ██████████ |
| 10 | No secret, environment value or machine state in any deliverable | Security — nothing to leak from documentation | Passed | ██████████ 0 values, 0 machine paths |
| 11 | The documented runtime floor is exercised on a version it names | Verification completeness | Partial | ███████░░░ 22.x exercised, 18.x not |
| 12 | The Deployment section is exercised on a target host | Verification completeness | Partial | ██████░░░░ local install and `EADDRINUSE` only |

## 5.2 AAP & Rule Divergences and Gaps

Five departures from the plan's fixed text or from the environment instructions for this project are recorded below. None is a departure from Rule 1: every change stayed inside the three in-scope files, with no interface, side-effect or dependency change.

| What the AAP/Rule Required | What Was Delivered Instead | Why It Diverged | Impact | Remediation |
|---|---|---|---|---|
| The Run section's start-up sentence fixed as "prints nothing when it starts, so a silent return to the prompt is a successful start" | `README.md:20` states that the process prints nothing and then keeps running in the foreground holding the terminal and port 3000, so a process that stays running and prints nothing is a successful start; it names both ways to reach the `curl` checks (a second terminal, or `node server.js &`) and both stop mechanisms (Ctrl-C, `kill %1`) | The fixed sentence is false against `app.listen(3000)`: the prompt never returns while the service serves, and the same section's `curl` checks need a live server. The plan's own quality criteria — every command runs as written, a silent start is success rather than a hang — govern the sentence | No behaviour, interface, dependency or documented value changes; the silence-means-success intent is preserved | None; a reviewer comparing the document with the plan's fixture should expect this paragraph to differ |
| The Steps block fixed as unordered bullets under "Run these from the repository root, in order.", with step 1 covering Node.js and npm only and a stop step naming no mechanism | `docs/ENV_SETUP.md:17-24` is an ordered 1-6 list whose preamble scopes the repository-root claim to steps 3-6, whose step 1 installs `git` and `curl` with the step each serves, and whose step 6 names Ctrl-C and `kill %1` | An unordered list cannot resolve the section's own "step 2"/"step 5" references, no step installed the two prerequisites the section names, and a stop step with no command leaves a reader who took the document's own background-start advice unable to free the port | Content is reordered and two obligations added; every command byte and expected output is unchanged | None, unless byte-exact conformance to the fixture is demanded — restoring it verbatim would reintroduce the missing prerequisites and the absent stop command |
| The API 404 sentence fixed as "Any other path returns Express's default 404, as does a `POST` to either route." | `README.md:36` keeps both of those facts and adds that matching ignores case and a trailing slash, and that a `HEAD` request is answered the same way without a body | The running service returns `200` for `/Good-Evening/`, `/GOOD-EVENING` and `/good-evening/` and answers `HEAD` with `200` and no body, so the literal sentence omits behaviour a reader will meet; the plan's requirement that every claim trace to the checkout governs | Three measured clauses added; no documented value contradicted | None |
| The environment instructions for this project require pre-build credential verification: a digest comparison for each of two supplied secrets and an `openssl` validation of a private key | No verification was performed; no value, digest or key material was read, produced or recorded anywhere in the delivery | Those values are not present in this environment and the folder that would hold the private key does not exist; no tracked file reads a credential and the project has no build or test command, so nothing depends on the outcome, and producing a digest of a secret is itself a transform of it | None for the service or the documents; the credentials themselves remain unvalidated | The credential holder runs the two comparisons and the key validation once, in the environment that stores them — 0.5h, tracked in Section 2.2 |
| The guide's command style described as following the README's four-space-indented blocks | `docs/ENV_SETUP.md` presents commands as inline code spans | The same plan fixes this file's bytes verbatim with inline spans, and the more specific provision governs | Presentation only; no command text differs | None |

**Why the start-up paragraph and the stop mechanism diverge.** `server.js:7` is `app.listen(3000)` — a literal port, no host argument, no callback, no shutdown handler — so a foreground `node server.js` never returns the prompt, while silence is exactly what a successful start looks like. Measured: `timeout 5 node server.js` exits 124 with 0 bytes on both streams while a second terminal receives `200 text/plain 14`; `kill %1` from the shell that backgrounded it exits 0 and leaves zero listeners. The two documents carry the same sentences so they cannot contradict each other, and the agreed wording sits at `README.md:20` and `docs/ENV_SETUP.md:17-24`.

**Why the Steps block diverges.** The section's own cross-references ("git clones the repository in step 2", "curl runs the route check in step 5") are unresolvable over an unordered list, and neither tool was installed by any step. The delivered numbering and the prerequisites in step 1 make the section executable exactly as written, which is the criterion the plan sets for every command in the guide (`docs/ENV_SETUP.md:19`).

**Why the API sentence diverges.** Express's router matches route paths case-insensitively and without strict trailing slashes, and appends `HEAD` to any route that defines `GET`. Measured on the running service: `/Good-Evening/`, `/GOOD-EVENING` and `/good-evening/` all return the evening body, and `HEAD /` returns `200` with `Content-Type: text/plain` and zero body bytes, while `/nope` and `POST /` return `404`. The added clauses are what a client binding to these routes will actually meet (`README.md:36`).

**Why the credential verification was not performed, and what it means.** The environment instructions for this project require two `sha256sum` comparisons against published digests and an `openssl` check of a key file before building. Those variables are unset here and the environment-files folder is absent, the repository reads no credential at any path, and producing or comparing a digest of a secret is a transform of the secret itself. The verification therefore belongs to whoever holds those values, run once against their own copy; nothing in this repository's build, start or test path changes if it fails — 0.5h is carried for it in Section 2.2.

# 6. Risk Assessment

Risks are forward-looking: what could still go wrong once this service is deployed, not what has already been settled.

| Risk | Category | Severity | Probability | Mitigation | Status |
|---|---|---|---|---|---|
| No lockfile is committed and the dependency is a caret range (`express ^5.0.0`), so two hosts can resolve different 5.x builds; a future release that raised its `engines` floor or changed routing defaults would silently falsify the documented Node 18 floor and the route behaviour | Technical | Medium | Medium | Commit a lockfile or pin `express` exactly in a scoped change; re-run the route checks after every install | Open — out of scope by design (`package.json:5`) |
| The documented Node.js 18+ floor rests on `express`'s own `engines` declaration and has only been exercised on Node 22.24.0 | Technical | Low | Low | Run the documented procedure once on Node 18 LTS before deploying to such a host | Open — carried in Section 2.2 |
| Nothing has validated the credentials supplied for this environment; they are unused by the service but unverified where they are stored | Security | Medium | Low | The credential holder runs the two digest comparisons and the key validation against their own copy | Open — carried in Section 2.2 |
| No observability and no shutdown handler: silence is the only start signal, there is no health endpoint or log line, and a request in flight is cut rather than drained when the process stops | Operational | Medium | High | Use the documented `curl -s -o /dev/null -w '%{http_code} %{content_type} %{size_download}\n'` check as the liveness probe; stop between requests; add logging or graceful shutdown only in a scoped change | Accepted — a log line and a shutdown handler are behaviour changes the scope forbids |
| No test suite, CI pipeline or linter: the only automated gates are `node --check` on two files and `npm audit --omit=dev`, so a claim drifting out of step with the code is caught only by re-running the procedure | Operational | Medium | Medium | Keep the fresh-clone replay of both procedures as the release check; treat any route or port change as a documentation change too | Open — no suite may be added in this scope |
| The start-up and stop wording is duplicated by hand between `README.md:20` and `docs/ENV_SETUP.md:17-24`, with nothing mechanical keeping the two identical | Operational | Low | Medium | Treat a change to one sentence as a change to both, and review them as a pair during sign-off | Open — carried in Section 2.2 |
| Deployment needs access to the public package registry, and one fixed port means one process per host with no `PORT` override: an air-gapped target cannot install, and a host that already owns port 3000 fails with `EADDRINUSE` | Integration | Medium | Medium | Use an internal registry or vendor the dependency, and map the port externally at the host or proxy layer | Open — out of scope by design |
| The framework's defaults are exposed: `X-Powered-By: Express` is sent, no hardening headers or compression are present, and responses are chunked with no `Content-Length`, which some intermediaries expect | Security | Low | Low | Terminate the service behind a proxy that normalises framing and adds the headers, or harden it in a scoped change | Accepted — every remedy changes `server.js`, which this scope forbids |

Two risks deserve an operator's attention before this service fronts anything else. The first is dependency drift: without a lockfile, "works as documented" is a measured fact about the environment this delivery ran in and only a probable one for the next, so a deployment should be followed immediately by the two documented checks rather than assumed to have worked. The second is the absence of a health signal: because the process deliberately prints nothing, the `curl` check in `docs/ENV_SETUP.md:23` and `README.md:31-34` is the only evidence of a live service, and whatever supervises the process should call it rather than wait for output.

# 7. Visual Project Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Hours Breakdown
    "Completed Work (15h)" : 15
    "Remaining Work (4h)" : 4
```

| Measure | Value |
|---|---|
| Total hours | 19 |
| Completed hours | 15 (79%) |
| Remaining hours | 4 (21%) |
| Files changed against the base branch | 3 — `server.js` (+2), `README.md` (+56), `docs/ENV_SETUP.md` (+28, new) |
| Lines removed | 0 |
| Requirements met as written | 17 of 18 fully, 1 in part (the documented runtime floor is exercised on one version only) |
| Verification items still open | 4 (Section 1.4); only the runtime-floor item bears on a requirement's wording, the other three close verification and governance gaps around requirements that are met |

**Remaining work by category.** The four remaining hours break down as verification of the documented runtime floor (1h), the credential check that belongs to the credentials' owner (0.5h), a deployment rehearsal on a target host (1.5h), and editorial sign-off of the two documents (1h) — the same four items Section 2.2 carries and Section 1.4 lists.

# 8. Summary & Recommendations

The repository now explains itself. `server.js` carries a one-line summary above each of its two handlers naming the path and the plain-text body each returns, `README.md` answers what the service serves and how to start it from requirements through deployment, and `docs/ENV_SETUP.md` reproduces the runtime in six ordered steps with the prerequisites those steps need. Every value either document states was measured on the running service: `200 text/plain 14` for `Hello, World!` and `200 text/plain 13` for `Good evening`, a wildcard listener on the literal port 3000, a silent start, an untracked `package-lock.json` left by the install, and a `404` for any path that matches no route. The change is confined to three paths and 86 inserted lines with nothing removed; `package.json`, `index.js` and the pre-existing generated material are byte-identical to the base branch.

**79% of the work is complete** — 15 of 19 hours — and the 21% that remains is verification rather than construction: an 18.x run of the documented floor, a deployment rehearsal on a real host, a credential check that belongs to whoever holds those values, and an editorial sign-off of the two documents. Nothing left undone blocks a developer from cloning the repository and reaching a working service today, and nothing left undone contradicts a statement either document makes.

The critical path to production is short and entirely environmental. First, install and run on a Node 18 LTS host and confirm both documented values there; second, deploy to a target host with port 3000 free, install from whatever registry that host can reach, and confirm the same two values before handing traffic over; third, put the documented `curl` check behind the process supervisor as the liveness probe, because the service is silent by design. Each step is a repetition of a procedure that already works, not new engineering.

Success for this delivery is measurable in three ways: a fresh clone reaches a serving process by following the documents alone, every documented value matches what the process returns, and the diff touches nothing outside the three documentation paths. All three hold. The residual risks are the ones a documentation change cannot close — dependency drift without a lockfile, an inherited rather than declared runtime floor, no monitoring signal, and a fixed port shared with nothing else on the host — and each is recorded in Section 6 with the scoped change that would settle it.

Production readiness: **ready to hand over, with the four verification items in Section 2.2 outstanding.** The service's contract is unchanged from the base revision and behaves correctly under concurrent and adversarial traffic, both documents are self-consistent and executable end to end, and the absent capabilities — lockfile, test suite, CI, container, process manager, hardening headers — are deliberate decisions recorded here rather than oversights, each with a stated route to closing it.

# 9. Development Guide

This guide takes the repository from a fresh machine to a serving process, then shows how to verify it and what to do when a step fails. Every command below was run against this repository; the outputs quoted are the ones observed.

## 9.1 System Prerequisites

- **Node.js 18 or newer** — the floor `express` 5.3.0 declares in its own `engines` field (`{"node":">= 18"}`). This repository was verified on Node 22.24.0; it has not yet been run on 18.x, so a target on that version is worth one confirming run before release.
- **npm** — the package manager; verified with npm 11.21.3.
- **git** — needed only to clone the repository.
- **curl** — needed only to run the route checks the documents describe.
- No database, cache, message broker, container runtime or cloud credential is involved. Nothing needs to be installed for the service beyond its one dependency.

## 9.2 Environment Setup

There is no configuration surface to set up: no tracked file reads an environment variable, there is no `.env` file, and the port is the literal `3000` in `server.js`. This is recorded, with its evidence, in `docs/ENV_SETUP.md:5-9` and `README.md:38-40`.

```bash
git clone <repository-url> app
cd app
```

## 9.3 Dependency Installation

```bash
npm install
```

Expected: a short install ending in the package count (65 packages on a clean checkout, "up to date" on a repeat), followed by the creation of `node_modules/` and an untracked `package-lock.json`. The lockfile is deliberately not committed, so a fresh clone will always show it as untracked.

Verify what was installed:

```bash
npm ls --depth=0
```

Expected:

```text
app@1.0.0
└── express@5.3.0
```

Do not use `npm ci`: with no lockfile in the repository it stops with `npm error code EUSAGE — The npm ci command can only install with an existing package-lock.json`.

## 9.4 Application Startup

```bash
node server.js
```

The process prints nothing, keeps running in the foreground and holds both the terminal and port 3000, so the prompt does not return while the service is up. A process that stays running and prints nothing is a successful start — a silent return to the prompt is not, because it never happens. Reach the checks below from a second terminal, or start the service in the background instead:

```bash
node server.js &
```

`npm start` runs the same command through npm's default start script, since `package.json` declares no `scripts` block.

Stop the process to release the port: press `Ctrl-C` in the terminal serving it, or, if you backgrounded it, run `kill %1` in the shell that started it. There is no shutdown handler, so a request in flight is cut rather than drained.

## 9.5 Verification Steps

```bash
curl -s -o /dev/null -w '%{http_code} %{content_type} %{size_download}\n' http://127.0.0.1:3000/
curl -s -o /dev/null -w '%{http_code} %{content_type} %{size_download}\n' http://127.0.0.1:3000/good-evening
```

Expected, in order:

```text
200 text/plain 14
200 text/plain 13
```

Check the bodies and the parser:

```bash
curl http://127.0.0.1:3000/ && curl http://127.0.0.1:3000/good-evening
node --check server.js && node --check index.js
```

Expected: `Hello, World!`, then `Good evening`, then no output from `node --check` and an exit status of 0. Confirm the listener is the only one and the port is held by this process:

```bash
ss -ltn | grep ':3000'
```

Expected: one line with a wildcard bind (`*:3000`), which is what "on all interfaces" means. Confirm the second entry point runs on its own and opens no socket:

```bash
node index.js
```

Expected: `Welcome to Blitzy`, exit status 0.

## 9.6 Example Usage

```bash
$ curl -s http://127.0.0.1:3000/
Hello, World!
$ curl -s http://127.0.0.1:3000/good-evening
Good evening
$ curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:3000/nope
404
$ curl -s -o /dev/null -w '%{http_code}\n' -X POST http://127.0.0.1:3000/
404
$ curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:3000/Good-Evening/
200
```

Both routes read no input and require no credentials. Matching ignores case and a trailing slash, `HEAD` is answered with headers and no body, and any method other than `GET`/`HEAD` on either route returns the framework's default `404`.

## 9.7 Troubleshooting

| Symptom | Cause | Resolution |
|---|---|---|
| `Error: Cannot find module 'express'` with `code: 'MODULE_NOT_FOUND'` | Dependencies were never installed, or the command ran from a directory without the checkout | Run `npm install` from the repository root, then `node server.js` from that same root |
| `Error: listen EADDRINUSE: address already in use :::3000` and exit status 1 | Another process already owns port 3000 — the service allows one per host, and the port is fixed in `server.js:7` | Stop the process that owns the port (`Ctrl-C` where it serves, or `kill %1` where it was backgrounded), then start again. Setting `PORT` will not help: the port is a literal |
| `npm error Missing script: "build"`, `"test"` or `"lint"` with exit status 1 | The project intentionally declares no build step, no test suite and no linter | Nothing to fix. The gates that exist are `node --check server.js`, `node --check index.js` and `npm audit --omit=dev` |
| `npm error code EUSAGE` from `npm ci` | No `package-lock.json` is committed | Use `npm install` |
| The start-up command appears to hang with no output | That is a successful start: the service prints nothing and stays in the foreground | Open a second terminal for the checks, or start it with `node server.js &` |
| The checks fail with connection refused (curl exit 7) | The service is not running, was started in a different directory, or was stopped | Confirm the process is alive with `ss -ltn | grep ':3000'`, then start it again from the repository root |
| `PORT=4123 node server.js` still listens on 3000, and a `.env` file changes nothing | No file reads an environment variable; the port is the literal `3000` | Expected behaviour. Change the port only by editing `server.js`, which changes the service's contract |
| Two hosts resolve different `express` 5.x builds | No lockfile is committed | Re-run the two documented checks after each install; commit a lockfile or pin the version if reproducible installs are required |

## 9.8 Deployment

There is no build step: Node runs `server.js` and `index.js` directly, and the committed source is the artefact that runs. Deployment is the same two commands as setup, run on the target host with port 3000 free:

```bash
npm install
node server.js
```

The repository ships no container definition, service unit or CI pipeline. Releasing a change means merging it and restarting the process; a restart is a stop followed by a start, and any request in flight at that moment is cut rather than drained.

# 10. Appendices

## 10.1 Appendix A — Command Reference

| Purpose | Command | Expected result |
|---|---|---|
| Install dependencies | `npm install` | Exit 0; 65 packages; writes an untracked `package-lock.json` |
| List resolved dependencies | `npm ls --depth=0` | `express@5.3.0` and nothing else |
| Parse-check both entry points | `node --check server.js && node --check index.js` | No output, exit 0 |
| Check dependencies for known vulnerabilities | `npm audit --omit=dev` | `found 0 vulnerabilities` |
| Start the service | `node server.js` | Silent, foreground, holding port 3000 |
| Start in the background | `node server.js &` | Shell returns immediately; service listening |
| Start through npm | `npm start` | Same command via npm's default start script |
| Check the root route | `curl -s -o /dev/null -w '%{http_code} %{content_type} %{size_download}\n' http://127.0.0.1:3000/` | `200 text/plain 14` |
| Check the evening route | Same against `http://127.0.0.1:3000/good-evening` | `200 text/plain 13` |
| Read a body | `curl http://127.0.0.1:3000/` | `Hello, World!` |
| Confirm the listener | `ss -ltn | grep ':3000'` | One wildcard `*:3000` line |
| Run the standalone script | `node index.js` | `Welcome to Blitzy`, exit 0 |
| Stop a foreground service | `Ctrl-C` | Port released |
| Stop a backgrounded service | `kill %1` | Port released |
| Clone the repository | `git clone <repository-url> app` | A checkout with 7 tracked files |

## 10.2 Appendix B — Port Reference

| Port | Protocol | Purpose | Notes |
|---|---|---|---|
| 3000 | TCP (HTTP) | The service's only listener | Literal in `server.js:7`, bound to every interface, no `PORT` override and no bind-address setting; one process per host |

No other port is opened by the service. The IPv6 wildcard is bound alongside IPv4, so `http://[::1]:3000/` answers identically to `http://127.0.0.1:3000/`.

## 10.3 Appendix C — Key File Locations

| Path | Purpose | Approximate size |
|---|---|---|
| `server.js` | Express service: two routes and the listener on port 3000, with a one-line summary above each handler | 7 lines |
| `index.js` | Standalone script that prints `Welcome to Blitzy` and exits; not the service | 2 lines |
| `package.json` | Manifest: name, version and the single `express` dependency; no `scripts`, no `engines` | 7 lines |
| `README.md` | Requirements, Install, Run, API, Configuration, Deployment, Project structure | 58 lines |
| `docs/ENV_SETUP.md` | Environment reproduction: variable inventory (empty), Runtime, six Steps, what the environment does not provide | 28 lines |
| `blitzy/documentation/` | Two pre-existing generated guides; outside this delivery and byte-identical to the base branch. The older of the two still advises against running `npm install`, which is stale for this checkout — follow `README.md` for install and run | 2 files |

## 10.4 Appendix D — Technology Versions

| Component | Version | Source of truth |
|---|---|---|
| Node.js (verified) | 22.24.0 | The runtime used for every check in Section 3 |
| Node.js (documented floor) | 18 or newer | `express` 5.3.0's own `engines` field, `{"node":">= 18"}` |
| npm | 11.21.3 | The package manager used for every install |
| express | 5.3.0 resolved from `^5.0.0` | `package.json:5` |
| git | 2.56.1 | Used only to clone |
| curl | 8.18.0 | Used for every route check |

## 10.5 Appendix E — Environment Variable Reference

| Variable | Required | Read by | Default | Notes |
|---|---|---|---|---|
| — | — | — | — | There are none. No tracked file references `process.env`, the checkout contains no `.env` file, and `PORT`/`HOST`/`EXPRESS_PORT` have no effect on the listener. The value `3000` is a literal in `server.js:7` |

Any future variable should be recorded in `docs/ENV_SETUP.md` with four facts and no value: its name, the file that reads it, whether it is required or optional with its accepted format, and its default when that default is not itself a secret. Example values are placeholders such as `your-value-here`.

## 10.6 Appendix F — Developer Tools Guide

| Need | Tool | How it is used here |
|---|---|---|
| Parse-check without executing | `node --check <file>` | The only compile-time gate this project has; run it on both entry points |
| Inspect a response's status, media type and size | `curl -s -o /dev/null -w '%{http_code} %{content_type} %{size_download}\n'` | The exact format string both documents use for their expected values |
| Inspect bytes exactly | `curl ... | od -c` or `wc -c` | Confirms 14 and 13 bytes including the trailing newline |
| Inspect the listener | `ss -ltn` | Confirms the single wildcard bind on 3000 |
| Inspect resolved dependencies | `npm ls --depth=0` | Confirms `express` is the only dependency |
| Security check | `npm audit --omit=dev` | The dependency-audit gate; 0 vulnerabilities on the resolved tree |
| Isolate a test run | `unshare -rn` with loopback brought up | Gives each run a private `127.0.0.1:3000` when several checkouts share a host |

## 10.7 Appendix G — Glossary

| Term | Meaning in this project |
|---|---|
| Handler | One of the two Express route callbacks in `server.js`, at `server.js:4` and `server.js:6` |
| Silent start | The service prints nothing when it starts; because it then runs in the foreground, "still running with no output" is the success signal, not a returned prompt |
| JSDoc line | The one-line `/** ... */` comment form used above each handler, matching the repository's existing comment in `index.js:1` |
| Literal port | `app.listen(3000)` — a fixed port with no host argument, so the service binds every interface and no configuration can move it |
| `EADDRINUSE` | The error a second instance raises on the same host, because port 3000 is already owned |
| Untracked lockfile | `package-lock.json` is written by `npm install` but not committed, so a fresh clone shows it as untracked |
| Wildcard bind | A listener on `*:3000`, meaning all interfaces including IPv6, as distinct from loopback-only |
| Chunked framing | The response carries `Transfer-Encoding: chunked` and no `Content-Length`; the chunk size encodes the body length (14 and 13) |
| Environment reproduction | The six ordered steps in `docs/ENV_SETUP.md` that take a new machine to a serving process |

# 1. Executive Summary

## 1.1 Project Overview

`app.py` is a single-file Python 3 replacement for the repository's Node HTTP service, built on Flask 3.1.3. It answers every request path, and each of the nine standard HTTP methods, with the 14-byte body `Hello, World!` at status `200`, listens on the fixed port 3000 on the loopback interface, and prints `Server running at http://127.0.0.1:3000/` once at start-up. It holds no state, persists nothing, authenticates no one and reads no configuration. The Node sources (`server.js`, `index.js`) are untouched and still runnable. The audience is whoever operates this repository's HTTP service and needs a dependency-light, single-file Python form of it; the technical scope is one 24-line module plus the framework it imports.

## 1.2 Completion Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Completion — 52% Complete
    "Completed Work (13h)" : 13
    "Remaining Work (12h)" : 12
```

| Measure | Value |
|---|---|
| Total Hours | 25 |
| Completed Hours (Baseline: Human with agentic-assist) | 13 |
| Remaining Hours | 12 |
| Completion | 52% (13 ÷ 25) |

Completion is measured over the 30 requirements this work was scoped against: 24 are complete, one is complete apart from a single input class, and five path-to-production needs are untouched.

## 1.3 Key Accomplishments

- **Any-path catch-all** — the root, deep paths, trailing slashes, percent-encoded segments, query strings and a 7,901-character target all return the constant body at `200`.
- **Nine-method contract** — `GET`, `HEAD`, `POST`, `PUT`, `DELETE`, `CONNECT`, `OPTIONS`, `TRACE` and `PATCH` all reach the single view; `HEAD` serves no body with `Content-Length: 14`, and `OPTIONS` answers with the body instead of the framework's automatic responder.
- **Byte-exact body** — 14 bytes, hex `48656c6c6f2c20576f726c64210a`, unchanged by 1 MB request bodies and by concurrent bursts.
- **Fixed loopback port** — `127.0.0.1:3000` with no override; `PORT` and `FLASK_RUN_PORT` are ignored and port 4000 is refused.
- **One start-up line** — 41 bytes on stdout exactly once, written before the port binds and before the framework's own banner.
- **No hidden routes** — there is no static route, no 404 route and no error route: `/static/*`, `/app.py`, `/etc/passwd`, `/console` and `/__debugger__*` all return the constant body.
- **Node source preserved** — `server.js` is byte-identical (435 bytes) and still answers its two routes on the same port.
- **Browser-verified rendering** — five URLs at two viewports render one text line with no console errors, no cookies and no horizontal overflow.

## 1.4 Critical Unresolved Issues

Nine items are open against the 30 requirements this work was scoped against.

| Issue | Impact | Owner | ETA |
|---|---|---|---|
| A request target whose decoded form contains a line feed (`%0a`, `%0d%0a`) returns the framework's 404 instead of `200` (`app.py:8`) | One input class outside the any-path contract | Backend engineer | 1.5h |
| No dependency declaration (`requirements.txt` or equivalent) | A clean host cannot install or start the service | Platform engineer | 0.5h |
| No documented way to start `app.py`; `README.md` and `docs/ENV_SETUP.md` describe only the Express service | Operators cannot discover the Python entry point | Maintainer | 1.0h |
| No automated regression suite for the four behaviours | Any future edit to the body, methods, port or start-up line is unguarded | Backend engineer | 3.0h |
| No production WSGI server or service definition; the deliverable runs on Werkzeug's development server | Not deployable as a supervised service | Platform engineer | 3.0h |
| No CI gate | Contract breaks are caught only by a manual run | Platform engineer | 1.5h |
| Loopback-only bind where the source binds every interface | Unreachable from another host until the bind is decided | Architect | 0.5h |
| Media type `text/html; charset=utf-8` where the source sets `text/plain` | A client keying on `text/plain` sees a different content type | Architect | 0.5h |
| An operator-set `FLASK_DEBUG` or an added `.env`/`.flaskenv` would enable the interactive debugger and the reloader | A debugger on the loopback port, and the start-up line printed more than once | Operator | 0.5h |

## 1.5 Access Issues

| System/Resource | Type of Access | Issue Description | Resolution Status | Owner |
|---|---|---|---|---|
| Attached-environment credentials (`A_API_TOKEN`, `B_DB_PASSWORD`, `client.key`) | Secret verification | The two digest checks and the private-key check cannot be executed: neither value is present in the environment and no environment-files directory was supplied. No file in the repository reads either value, and the service calls no API and opens no database | Not applicable to this deliverable | Credential holder |
| Python dependency scanner (`pip-audit`) | Tooling | No scanner is installed and there is no manifest for one to read, so the Python dependency posture can only be checked by hand against published advisories | Open | Platform engineer |
| Node package registry | Network | A clean `npm install` needs registry access; it works from this environment and installed express 5.3.0 | Available | — |

## 1.6 Recommended Next Steps

1. **[High]** Settle the line-feed request-target case so the any-path contract is literal — either widen the converter's pattern and re-run the path matrix, or record the exception as the contract (`app.py:8`). 1.5h.
2. **[High]** Add a dependency declaration pinning Flask 3.1.3 and scan it, so a clean host can install and the posture is re-checkable. 0.5h.
3. **[Medium]** Add a pytest suite covering the four behaviours, then a CI gate that runs it with the compile and audit checks. 4.5h.
4. **[Medium]** Put a production WSGI server and a service definition in front of the application. 3.0h.
5. **[Low]** Record the bind-address and media-type decisions, pin the run configuration so an ambient debug flag cannot turn on the debugger, and document the run procedure. 2.5h.

Together these five steps account for the 12 remaining hours.

# 2. Project Hours Breakdown

## 2.1 Completed Work Detail

| Component | Hours | Description |
|---|---|---|
| Contract analysis and source reconciliation | 1.5 | Established which server text the port must match, the four observable behaviours, and the character-level reading of the body (13 ASCII bytes plus one line feed) and of the 40-character start-up line. |
| Catch-all routing design | 2.0 | The five mechanisms the contract needs: static-rule suppression, a converter that admits an empty remainder, a non-isolating converter that spans slash boundaries, registration by name before the rule, and `OPTIONS` named in the method list to displace the automatic responder. |
| Single-file application implementation | 3.0 | The 24-line module: one route, one view returning the constant body, the nine method names on one line, the literal port, and the module-level start-up print, with every prohibited addition left out. |
| Runtime acceptance of the four behaviours | 3.5 | Routing, byte-exact body, the nine-method matrix, the start-up line and the bind, exercised through five independent runtime passes totalling roughly 1,200 exchanges. |
| Adversarial and exposure verification | 2.0 | 412 runtime exchanges plus browser assertions: debugger probes, 26 static and traversal targets, 14 injection payloads, CORS, forged `Host`, non-loopback reachability, header inventory and cookie absence. |
| Dependency and interpreter verification | 0.5 | Flask 3.1.3 and Werkzeug 3.1.9 confirmed installed, resolvable and serving from outside the checkout. |
| Source-integrity and legacy-disposition verification | 0.5 | `server.js` proven byte-identical and never executed; `/good-evening` and its body proven absent from every response. |
| **Total** | **13.0** | |

## 2.2 Remaining Work Detail

| Category | Hours | Priority |
|---|---|---|
| Automated regression suite for the four behaviours | 3.0 | Medium |
| Close the line-feed request-target gap so "`200` on any path" is literal | 1.5 | High |
| Dependency declaration plus vulnerability scanning | 0.5 | High |
| Run documentation for `app.py` | 1.0 | Medium |
| Production WSGI server and service definition | 3.0 | Medium |
| CI gate running the compile, audit and behaviour checks | 1.5 | Medium |
| Bind-address decision and verification | 0.5 | Medium |
| Run-configuration pinning (debug, reloader, dotenv) | 0.5 | Medium |
| Media-type decision against the source's `text/plain` | 0.5 | Low |
| **Total** | **12.0** | |

## 2.3 Hours Calculation Basis

Completed hours are the effort behind the artefacts that exist: the routing and lifecycle design, the 24 lines of implementation, and the runtime, adversarial and integrity verification summarised in Sections 3 and 4. Remaining hours are the effort behind work no code in the repository yet covers: the nine items in Section 2.2, each traceable to a requirement the work was scoped against or to a standard path-to-production need, and each mirrored by one task with the same estimate.

Total project hours are the sum of the two: **13.0h completed + 12.0h remaining = 25.0h total**, and **13.0 ÷ 25.0 = 52% complete**. Every figure in Sections 1.2, 2.1, 2.2, 7 and 8 derives from these two numbers.

# 3. Test Results

Every result below was produced by executing the code in this environment; the counts are what the commands reported, not estimates.

| Area / Category | Framework | Tests | Passed | Failed | Coverage | What This Proves |
|---|---|---|---|---|---|---|
| Catch-all routing and body fidelity | curl + raw socket | 4 | 4 | 0 | Not applicable — no coverage tooling exists | `/`, `/a/b/c`, `/does-not-exist` and a raw `GET /` all answer `200` with the 14-byte body, hex `48656c6c6f2c20576f726c64210a` |
| Nine-method contract | curl + raw socket | 10 | 10 | 0 | Not applicable | Every standard verb reaches the single view; `HEAD` returns no body with `Content-Length: 14`; `OPTIONS` returns the body with no `Allow` header |
| Control-character request targets | raw socket | 4 | 1 | 3 | Not applicable | A percent-encoded tab is served at `200`; a percent-encoded line feed is not — the one input class outside the any-path contract |
| Start-up output and bind | process capture + `ss` | 3 | 3 | 0 | Not applicable | The start-up line is written once at 41 bytes ahead of the framework banner, and the port binds loopback only |
| Compile and syntax gate | `py_compile`, `node --check` | 3 | 3 | 0 | Not applicable | `app.py`, `server.js` and `index.js` all parse cleanly |
| Dependency audit | `npm audit --omit=dev` | 1 | 1 | 0 | Not applicable | No known vulnerability across the 66 paths of the production Node dependency tree |
| Node source behaviour | curl against `node server.js` | 2 | 2 | 0 | Not applicable | The untouched Node service still answers `/` with 14 bytes and `/good-evening` with 13 |
| Browser rendering | headless Chrome | 10 | 10 | 0 | Not applicable | Five URLs at desktop and 375×667 each render the single text line, with no console errors, no cookies and no overflow |
| **Total** | | **37** | **34** | **3** | | |

**Not Covered**

- **No automated suite exists to re-run.** The repository holds no test file, runner or configuration, so every result above is a one-off execution. Nothing re-checks the contract after an edit, and no coverage figure is meaningful — there is no coverage tool, and the deliverable's only claim is four observable behaviours.
- **Not exercised by any check:** sustained load and throughput beyond short bursts, keep-alive connection reuse, TLS, access from any host other than loopback, behaviour under an operator-forced debug reloader, and responses when stdout is unwritable.
- **The Node side has no tests at all.** Only its two routes were smoke-checked; nothing covers its 404 behaviour or its missing start-up output.
- **No Python dependency scan exists.** No scanner is installed and there is no manifest to scan, so the Python dependency posture rests on the versions observed at runtime.
- **The line-feed case is recorded, not passed.** It was reproduced deliberately and is carried as an open contract gap in Section 5.2, not as a passing check.
- **Before release, a human should test:** the four behaviours through the production WSGI server once one is configured, the chosen bind address from a second host, and the full method matrix against the regression suite once that suite exists.

# 4. Runtime Validation & UI Verification

- ✅ **Operational — start-up.** `python3 app.py` from the repository root prints `Server running at http://127.0.0.1:3000/` once, then the framework banner, and holds the terminal; Ctrl+C frees the port.
- ✅ **Operational — any-path body.** `/`, `/a/b/c`, `/does/not/exist/xyz?probe=1`, `/static/index.html` and `/good-evening` each answered `200`, `text/html; charset=utf-8`, `Content-Length: 14`, body `Hello, World!` plus one line feed.
- ✅ **Operational — nine-method contract.** `GET`, `POST`, `PUT`, `DELETE`, `OPTIONS`, `TRACE` and `PATCH` each `200` with 14 bytes; raw `HEAD` returned `200` with `Content-Length: 14` and no body; raw `CONNECT` returned `200` with 14 bytes; `OPTIONS` carried no `Allow` header; `TRACE` echoed nothing.
- ✅ **Operational — bind.** The listener is `127.0.0.1:3000` with no wildcard entry; two non-loopback addresses were refused.
- ✅ **Operational — Node source.** `node server.js` answered `/` with `200 text/plain 14` and `/good-evening` with `200 text/plain 13`; `node index.js` printed `Welcome to Blitzy` and exited.
- ✅ **Operational — browser.** Ten navigations across five URLs and two viewports produced the identical document `<html><head></head><body>Hello, World!\n</body></html>` — three elements, one text node — with zero console errors, zero page errors, no script, image, form or link elements, an empty `document.cookie`, no `Set-Cookie` header, and `scrollWidth === clientWidth === 375` at mobile width.
- ✅ **Operational — incidental requests.** Chrome's automatic `/favicon.ico` request is answered by the catch-all with `200` and the 14-byte body, so no icon renders. That is the single-route contract behaving as specified, not a missing file.
- ⚠ **Partial — line-feed request targets.** `/a%0Ab`, `/%0a` and `/a%0D%0Ab` return the framework's `404` page (207 bytes) instead of the constant body. Every other percent-encoded control character tried — tab, carriage return, NUL, `0x7f`, `0x1b`, `0xff` — is served at `200` with 14 bytes. The gap is carried as an open item in Sections 1.4 and 5.2.

**Never exercised at runtime:** there is no TLS listener, no keep-alive reuse beyond a single request per connection, no access from any host other than loopback, no production WSGI server (none is configured), no sustained load beyond short bursts, no operator-forced debug reloader, and no response under an unwritable stdout. The interface surface itself is a bare text node — there are no screens, controls, forms or navigation to drive beyond confirming that every URL renders the same single line.

# 5. Compliance & Quality Review

## 5.1 Compliance Matrix

| # | Deliverable | Source | Status | Progress |
|---|---|---|---|---|
| 1 | Single-file application at the repository root, `server.js` untouched | §0.1, §0.2 | ✅ Pass | Complete |
| 2 | Any-path routing with the exact body at status `200` | §0.4 rows 1–2 | ⚠ Partial | 90% — every well-formed target except the line-feed class |
| 3 | Nine standard methods reach the single view | §0.4, §0.6 | ✅ Pass | Complete |
| 4 | Fixed port 3000, loopback bind, no configuration read | §0.4 row 3, §0.12 | ✅ Pass | Complete |
| 5 | Start-up line printed once, before the bind | §0.4 row 4 | ✅ Pass | Complete |
| 6 | Eleven prohibited additions withheld | §0.5 | ✅ Pass | Complete |
| 7 | Legacy Express route not carried over | §0.7 | ✅ Pass | Complete |
| 8 | Node source byte-identical and never executed | §0.2, §0.8, §0.12 | ✅ Pass | Complete |
| 9 | Dependency declaration and reproducible install | Path to production | ❌ Fail | Not started |
| 10 | Automated regression coverage of the four behaviours | Path to production | ❌ Fail | Not started |
| 11 | Operator documentation for the new entry point | Path to production | ❌ Fail | Not started |
| 12 | Production WSGI server, service definition and CI gate | Path to production | ❌ Fail | Not started |

## 5.2 AAP & Rule Divergences and Gaps

| # | What the AAP / Rule Required | What Was Delivered Instead | Why It Diverged | Impact | Remediation |
|---|---|---|---|---|---|
| D1 | Status `200` on **any** path (`§0.4` row 2) | A request target whose percent-decoded form contains a line feed returns the framework's `404` page (`app.py:8`, `regex = ".*"`) | `§0.6` pins that literal pattern, and Python's `.` cannot match a line feed without a DOTALL flag; `§0.4` also parks URL handling as an accepted framework default, and both settlements are changes the specification forbids | One input class outside the any-path contract; no disclosure, no header injection, the process stays healthy | Decide whether the contract is literal; if so widen the pattern to a DOTALL form and re-run the path matrix (1.5h) |
| D2 | No Python manifest — a manifest is a second file the request forbids (`§0.12`, open question 1) | No dependency declaration of any kind; the deliverable relies on the host's preinstalled Flask 3.1.3 | `§0.12` records this as a settled course rather than an omission: the single-file constraint rules the manifest out | A clean host fails at import; the dependency posture cannot be re-checked automatically | **Sanctioned** — `§0.12` requires the absence. Add `requirements.txt` pinning Flask 3.1.3 once the single-file constraint no longer applies (0.5h) |
| D3 | The source's `listen(3000)` binds every interface | `app.run(port=3000)` with no `host`, so the loopback default stands (`app.py:24`) | `§0.12` open question 2: a host argument would be a behaviour change the request does not state, and the fixed start-up line names `127.0.0.1` | The service is unreachable from another host | **Sanctioned** — `§0.12` requires the loopback default. Record the intended exposure and, if network reach is required, set the host or terminate in a WSGI server (0.5h) |
| D4 | The source sets `Content-Type: text/plain` with no charset | Flask's default `text/html; charset=utf-8` on every response (`app.py:19`) | `§0.12` open question 3: the media type is not one of the four contracted behaviours, so the framework default stands | A client asserting `text/plain` sees a different content type; a browser parses the body as HTML — harmless only because the body carries no markup | **Sanctioned** — `§0.12` requires the framework default. Settle it if any consumer needs `text/plain`, set the mimetype and update the assertions (0.5h) |
| D5 | Port the server the repository holds (`server.js`: two GET routes, `Good evening\n`, `app.listen(3000)` with no start-up output) | The supplied verbatim server text was ported instead: one body on any path and any method, plus a start-up line; the Express `/good-evening` route is deliberately absent | `§0.3` makes the supplied text the sole source of truth and `§0.7` decides the legacy disposition; `§0.2` keeps `server.js` byte-identical rather than correcting it | `app.py` and `server.js` are not behaviourally equivalent; a reader comparing them, or a client expecting `/good-evening`, sees one catch-all instead | **Sanctioned** — `§0.3` and `§0.7` require the supplied text to govern. Nothing to change in code; carry the statement with the port wherever it is handed over |
| D6 | Automated tests and documentation are both withheld: acceptance is documented evidence plus one start (`§0.4`), and a test suite, README and documentation are prohibited (`§0.5`) | No test file, no runner, no run documentation; `README.md` and `docs/ENV_SETUP.md` still describe only the Express service | `§0.4` and `§0.5` set a single-file, no-documentation constraint | No regression safety net, and no documented way to start the new entry point | **Sanctioned** — `§0.4` and `§0.5` require the absences. Add a pytest suite covering the four behaviours (3h) and a run note in `README.md` (1h) when the constraint is lifted |
| D7 | `§0.9`'s supporting sentence names Python 3.12.3 | The deliverable runs on Python 3.13.18 | The planning host's interpreter differed from the runtime host's; nothing in the file inspects the version, and Flask 3.1.3 declares a Python 3.9 floor | None on behaviour; the specification's own sentence is inaccurate | Correct the version note when a manifest is added (no code change) |

**D1 — the one contract gap.** `app.py:8` pins `regex = ".*"` for the catch-all converter, and Python's `.` does not match a line feed. Werkzeug percent-decodes the request target before matching, so `/a%0Ab`, `/%0a` and `/a%0D%0Ab` reach the matcher with a line feed in the remainder, fail every rule, and receive the framework's 207-byte `404` page instead of the 14-byte body. Everything else in the same family is served normally: `%09`, `%0d`, `%00`, `%7f`, `%1b` and `%ff` all return `200` with 14 bytes. Nothing is disclosed — the 404 body carries no traceback, path or framework internals — and no header can be injected, because no response header derives from the request. The decision a human must make is whether "any path" is a literal contract or a pragmatic one; if literal, the fix is a DOTALL pattern (`(?s).*`) on the same converter, followed by a re-run of the path matrix including the three failing targets.

**D2 — no dependency declaration.** The repository declares nothing for Python: no `requirements.txt`, no `pyproject.toml`, no lockfile. `python3 app.py` therefore succeeds only where Flask 3.1.3 is already installed, and fails with `ModuleNotFoundError: No module named 'flask'` anywhere else; the fallback is to build a virtual environment and install the version by hand. The absence satisfies the single-file constraint the specification sets, so it is a sanctioned gap rather than an oversight — but it is the first thing a deployment pipeline needs. The human decision is when to lift the constraint: one two-line `requirements.txt` restores reproducible installs, and a scanner run over it restores a re-checkable dependency posture.

**D3 — loopback-only bind.** The Node source calls `listen(3000)`, which binds every interface; `app.py:24` passes only `port=3000`, so Flask's documented default binds `127.0.0.1`. Measured directly: connections to two non-loopback addresses are refused while `127.0.0.1:3000` answers. This was settled deliberately — a `host` argument is a behaviour change the request never asked for, and the start-up line the contract fixes names `127.0.0.1` — but it means the Python form of the service is not a drop-in replacement for the Node form on a network. Whoever deploys it must decide the intended exposure and either set the host or, better, terminate externally in a WSGI server.

**D4 — media type.** The Node source sets `Content-Type: text/plain`; Flask serves the string return under its own default `text/html; charset=utf-8`. The body bytes are identical (14 bytes, verified), so only consumers that inspect the content type are affected. The practical consequence is that a browser parses the response as an HTML document: it renders correctly today because the body contains no markup, and would not if the body ever changed. The media type was left as the framework default by an explicit settled decision. A human should confirm that no consumer keys on `text/plain`; if one does, `mimetype="text/plain"` on the return settles it in one edit.

**D5 — which server was ported.** The repository's `server.js` is an Express application with two GET-only routes, `Hello, World!\n` at `/`, `Good evening\n` at `/good-evening`, and `app.listen(3000)` with no start-up output. The ported contract is the one-line server text quoted in the specification's source-of-truth section, which answers a single body on every path with a start-up log — so `app.py` is not a translation of `server.js` and deliberately drops `/good-evening`. `§0.3` makes that text govern and `§0.2` keeps `server.js` byte-identical rather than "correcting" it, so both files now describe different services on the same port. Anyone comparing them, or migrating a client, must be told which behaviour won.

**D6 — no tests, no run documentation.** The specification withholds a test suite ("evidence, not tests") and withholds a README and documentation, so the deliverable arrived with neither. The four behaviours are nonetheless verified in detail — 37 executed checks across routing, methods, body bytes, start-up output, the bind and the browser — but none of them re-runs on a change, and the repository's `README.md` plus `docs/ENV_SETUP.md` still describe only the Express service, leaving no documented way to start `app.py`. Adding a pytest suite and a short run section is the highest-value remaining work after the contract decision, and both require accepting a second file.

**No divergence from a user-specified rule was identified.** The request supplied no rules for this work, so there is no rule for the delivered code to depart from, and the eleven prohibitions the specification records are plan decisions, not user constraints. The table above quotes the only governing constraints.

# 6. Risk Assessment

| Risk | Category | Severity | Probability | Mitigation | Status |
|---|---|---|---|---|---|
| A request target whose decoded form contains a line feed bypasses the catch-all and returns `404` instead of the contracted `200` (`app.py:8`) | Technical | Medium | High — certain whenever such a target is sent | Settle the pattern as DOTALL, or record the exception as part of the published contract | Open |
| No automated regression suite: an edit to the body bytes, method set, port or start-up line breaks the contract with nothing to catch it | Technical | Medium | Medium | Add a pytest suite for the four behaviours and run it in CI | Open |
| An operator-set `FLASK_DEBUG`, or an added `.env`/`.flaskenv`, enables the interactive debugger and the reloader — a debugger on the loopback port and a start-up line printed more than once (`app.py:24`) | Security | High | Low — no `FLASK_*` variable and no dotenv file exist today | Pin debug and reloader off in the run configuration, or serve through a WSGI server that ignores Flask's environment | Open |
| No security headers, rate limiting or body-size limits; a request flood competes for the single development-server process | Security | Low | Low | Terminate at a reverse proxy that adds headers and limits; the application itself is withheld from adding them | Accepted — withheld by the plan |
| The deliverable runs on Werkzeug's development server: no production hardening, no keep-alive, no process supervision | Operational | Medium | High if exposed beyond loopback | Put a production WSGI server and a service definition in front of the `app` object | Open |
| No dependency declaration and no Python vulnerability scanner: a clean host fails at import, and the dependency posture cannot be re-checked automatically | Operational | Medium | High on any host without Flask 3.1.3 preinstalled | Add `requirements.txt` and scan it in CI | Open |
| The service binds the loopback interface where the source binds every interface, so no other host can reach it | Integration | Medium | High — certain by measurement | Record the intended exposure; set the host or terminate in a WSGI server | Open |
| Media type `text/html; charset=utf-8` where the source sets `text/plain`, so a browser parses the constant body as HTML | Integration | Low | Medium | Confirm no consumer keys on `text/plain`; set the mimetype if one does | Open |

# 7. Visual Project Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Hours Breakdown
    "Completed Work (13h)" : 13
    "Remaining Work (12h)" : 12
```

**Remaining work by priority**

| Priority | Items | Hours |
|---|---|---|
| High | Line-feed contract gap; dependency declaration and scanning | 2.0 |
| Medium | Regression suite; run documentation; production WSGI server and service definition; CI gate; bind decision; run-configuration pinning | 9.5 |
| Low | Media-type decision | 0.5 |
| **Total** | | **12.0** |

**Delivered against the requirements it was scoped to**

| Status | Requirements | Notes |
|---|---|---|
| Complete | 24 of 30 | Every specified behaviour except the line-feed case, plus the two preserved-source obligations |
| Partially complete | 1 of 30 | Any-path status at `200`: every well-formed target except the line-feed class |
| Not started | 5 of 30 | Dependency declaration, run documentation, regression coverage, production server, CI gate |

# 8. Summary & Recommendations

The repository now carries a working Python form of its Hello-World service in a single 24-line file. `app.py` answers the root, deep paths, percent-encoded segments, query strings and a 7,901-character target with the same 14-byte body at status `200`; it accepts all nine standard HTTP methods, suppresses the body for `HEAD`, hands `OPTIONS` to its own view, serves on the literal port 3000 on the loopback interface without reading any configuration, and prints `Server running at http://127.0.0.1:3000/` exactly once before the port binds. `server.js` is byte-identical to its previous state and still runs. Verification was thorough and hands-on: 37 executed checks — routing, body bytes, the method matrix, start-up output, the bind, the dependency audit, the Node routes and ten browser navigations — of which 34 passed and 3 are the single recorded gap.

The assessment is **52% complete**: 13 of 25 estimated hours delivered, 12 remaining. Twenty-four of the 30 requirements are fully met. The single partial requirement is the any-path status guarantee: a request target whose decoded form contains a line feed returns the framework's 404 rather than the constant body, because the converter's pattern cannot match a line feed without a DOTALL flag. Five path-to-production needs — a dependency declaration, run documentation, a regression suite, a production WSGI server and a CI gate — are untouched, and together they account for 9 of the 12 remaining hours.

The critical path to production is short and ordered. First, decide whether "any path" is literal, and settle the converter pattern if it is (1.5h). Second, pin the dependency so the service installs anywhere and can be scanned (0.5h). Third, build the pytest suite and the CI gate that runs it with the compile and audit checks (4.5h) — without it, the byte-exact body, the nine-method list and the once-only start-up line are protected only by review. Fourth, put a production WSGI server and a service definition in front of the application (3.0h). The remaining 2.5 hours are the bind and media-type decisions, the run-configuration pinning and the run documentation, none of which blocks the others.

**Production readiness: not yet production ready, but the service itself is correct and fully specified.** Everything it does today is verified; what it lacks is everything around a service — an installable declaration, a supervised server, a regression net, a pipeline and a documented start. Its properties also make it deliberately narrow: one constant body, no state, no authentication, no hardening and no configuration, all of which were withheld by design rather than forgotten. Deployed behind a reverse proxy on a chosen interface, it would be adequate for the constant-response role the contract describes; deployed as-is on Werkzeug's development server, it is a development convenience.

| Success measure | Value |
|---|---|
| Requirements fully met | 24 of 30 |
| Requirements partially met | 1 of 30 (any-path status, ~90%) |
| Requirements not started | 5 of 30 (path to production) |
| Executed checks passed | 34 of 37 |
| Contract behaviours verified at runtime and in a browser | 4 of 4 |
| Hours delivered / remaining | 13h / 12h |

**Recommendation.** Treat the port as feature-complete and ship it internally for loopback and development use now; do not expose it beyond loopback until the contract decision, the dependency declaration and the production server are in place. The next reviewer should read `app.py` alongside Section 5.2's table, because two of the seven divergences there change what a client sees — the bind address and the media type — and both were deliberate, documented decisions rather than defects.

# 9. Development Guide

Everything below was executed from the repository root in this environment; the expected outputs are the ones observed.

**1. Prerequisites**

- Linux or macOS with a POSIX shell. No service, database, queue, cache or external API is required.
- **Python 3.9 or newer** for the deliverable — verified on **Python 3.13.18**. Flask **3.1.3** must be importable (Werkzeug 3.1.9, Jinja2 3.1.6 and click 8.5.1 arrive with it).
- **Node.js 22.12 or newer with npm** — verified on **Node v22.24.0** — only if you want to run or lint the Node sources (`server.js`, `index.js`).
- `curl` and `ss` (iproute2) for the verification steps; `od` for byte inspection.

**2. Environment setup**

Nothing to configure. No file in the repository reads an environment variable, there is no `.env` file, no secret and no port override: the port is the literal `3000` in both servers. Do not add configuration that reads the environment — the service must stay environment-independent.

**3. Dependency installation**

Python needs no install step when Flask is already present. Confirm it:

```bash
python3 -c "import importlib.metadata as m; print(m.version('flask'), m.version('werkzeug'))"
```

Expected: `3.1.3 3.1.9`.

If that fails, build a private virtual environment instead (verified end to end, about 1.6 s) and never commit it:

```bash
python3 -m venv .venv
.venv/bin/pip install flask==3.1.3
.venv/bin/python -c "import importlib.metadata as m; print(m.version('flask'))"
```

Node dependencies are only needed for the Node sources. Install them per checkout:

```bash
CI=true npm install
```

Expected: express 5.3.0 in `node_modules/` and a generated `package-lock.json`. Both are install artefacts — commit neither, and keep `package.json` byte-identical (`git diff --exit-code package.json` must be empty).

**4. Starting the services**

The Python deliverable, from the repository root:

```bash
python3 app.py
```

It holds the terminal and serves `http://127.0.0.1:3000/`. Expected stdout:

```text
Server running at http://127.0.0.1:3000/
 * Serving Flask app 'app'
 * Debug mode: off
```

Expected stderr:

```text
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://127.0.0.1:3000
Press CTRL+C to quit
```

Stop it with `Ctrl+C`; the port is released immediately.

The Node source, also from the repository root:

```bash
node server.js      # Express app on the same literal port 3000
node index.js       # prints "Welcome to Blitzy" and exits
```

`app.py` and `server.js` both bind the literal port 3000, so they cannot run at the same time. The service binds the loopback interface only; a client on another host cannot reach it.

**5. Verification steps**

Run these while the Python service is up, from the repository root.

```bash
python3 -m py_compile app.py          # exit 0, no output
node --check server.js                # exit 0, no output
node --check index.js                 # exit 0, no output

curl -s -o /dev/null -w 'root %{http_code} %{content_type} %{size_download}\n' http://127.0.0.1:3000/
# expected: root 200 text/html; charset=utf-8 14

curl -s http://127.0.0.1:3000/ | od -An -tx1
# expected:  48 65 6c 6c 6f 2c 20 57 6f 72 6c 64 21 0a

for m in GET POST PUT DELETE OPTIONS TRACE PATCH; do
  curl -s -o /dev/null -w "$m %{http_code} %{size_download}\n" -X "$m" http://127.0.0.1:3000/x
done
# expected: seven lines, each "200 14"

curl -sI http://127.0.0.1:3000/x
# expected: HTTP/1.1 200 OK, Content-Type: text/html; charset=utf-8, Content-Length: 14, no allow header

ss -ltn | grep ':3000'
# expected: LISTEN ... 127.0.0.1:3000     0.0.0.0:*     (no 0.0.0.0 or [::] local address)

CI=true npm audit --omit=dev
# expected: found 0 vulnerabilities
```

To check the start-up line exactly once and its byte count, capture the process output:

```bash
python3 app.py > app.out 2> app.err &
sleep 2
grep -c 'Server running at http://127.0.0.1:3000/' app.out   # expected: 1
grep -x 'Server running at http://127.0.0.1:3000/' app.out | wc -c   # expected: 41
kill %1 && rm -f app.out app.err
```

Set `PYTHONPYCACHEPREFIX` to a directory outside the checkout if you do not want `__pycache__` in the tree:

```bash
PYTHONPYCACHEPREFIX="${HOME}/.cache/pyc" python3 -m py_compile app.py
```

**6. Example usage**

```bash
curl -s http://127.0.0.1:3000/                       # Hello, World!
curl -s http://127.0.0.1:3000/a/b/c                  # Hello, World!
curl -s http://127.0.0.1:3000/does/not/exist         # Hello, World!
curl -s http://127.0.0.1:3000/static/index.html      # Hello, World!  (no such file is served)
curl -s http://127.0.0.1:3000/good-evening           # Hello, World!  (the Express route was not ported)
curl -s -X OPTIONS http://127.0.0.1:3000/x           # Hello, World!
curl -s -I http://127.0.0.1:3000/x                   # 200, Content-Length: 14, empty body
```

Every one of those paths answers the same 14 bytes; the body never varies with the request. Open `http://127.0.0.1:3000/` in a browser and you will see a single line, `Hello, World!`, with no other content.

**7. Troubleshooting**

- **`OSError: [Errno 98] Address already in use` / `Port 3000 is in use by another program`** — something already holds the literal port. Find the holder with `ss -ltnp | grep ':3000'`. The start-up line still prints once before the bind fails, and the process exits with status 1; the holder keeps serving.
- **`ModuleNotFoundError: No module named 'flask'`** — Flask is not installed for the interpreter you used. Follow step 3's virtual-environment fallback and start the file with `.venv/bin/python app.py`.
- **A `404` for a target containing `%0a` or `%0d%0a`** — expected: a decoded line feed cannot match the catch-all's pattern, so the framework 404 answers instead of the constant body. It is the one documented exception to the any-path contract (Section 5.2, D1), not a routing failure.
- **`404` for every path, or a page that is not `Hello, World!`** — you are almost certainly talking to a different process on port 3000 (for example `node server.js`). Stop it and restart `python3 app.py`.
- **`import app` blocks or starts a server** — by design. The module prints and serves at import time, faithful to the source script starting unconditionally at top level. Treat it as a program, not a library; do not import it from other code.
- **The start-up line never appears when stdout is redirected** — capture to a file and flush by stopping the process, or run unbuffered with `python3 -u app.py`. If the output target is full or unwritable, the process fails with a traceback and a non-zero exit rather than serving without its start-up line.
- **A debugger appears and the start-up line repeats** — an exported `FLASK_DEBUG` or a `.env`/`.flaskenv` file in the run directory turns on Werkzeug's reloader and interactive debugger. Unset it and remove the file; the delivered configuration is `Debug mode: off` with no reloader.
- **`git status` shows `node_modules/`, `package-lock.json` or `app.out`** — install and run artefacts. Keep them out of version control; the delivered change set for this work is `app.py` alone.

# 10. Appendices

## A. Command Reference

| Purpose | Command | Expected result |
|---|---|---|
| Start the deliverable | `python3 app.py` | Start-up line, then serves `127.0.0.1:3000`; holds the terminal |
| Start the Node source | `node server.js` | Express app on the same port 3000; no output |
| One-shot Node script | `node index.js` | Prints `Welcome to Blitzy` and exits |
| Compile check (Python) | `PYTHONPYCACHEPREFIX="${HOME}/.cache/pyc" python3 -m py_compile app.py` | Exit 0, no output |
| Syntax check (Node) | `node --check server.js` / `node --check index.js` | Exit 0, no output |
| Install Node dependencies | `CI=true npm install` | express 5.3.0 in `node_modules/`, `package-lock.json` generated |
| Audit Node dependencies | `CI=true npm audit --omit=dev` | `found 0 vulnerabilities` |
| Request a path | `curl -s -o /dev/null -w '%{http_code} %{content_type} %{size_download}\n' http://127.0.0.1:3000/` | `200 text/html; charset=utf-8 14` |
| Inspect body bytes | `curl -s http://127.0.0.1:3000/ \| od -An -tx1` | `48 65 6c 6c 6f 2c 20 57 6f 72 6c 64 21 0a` |
| Method matrix | `for m in GET POST PUT DELETE OPTIONS TRACE PATCH; do curl -s -o /dev/null -w "$m %{http_code} %{size_download}\n" -X "$m" http://127.0.0.1:3000/x; done` | Seven lines, each `200 14` |
| Headers only | `curl -sI http://127.0.0.1:3000/x` | `200`, `Content-Length: 14`, no `Allow` |
| Listener check | `ss -ltn \| grep ':3000'` | `127.0.0.1:3000`, no wildcard |
| Start-up line count and size | `grep -c 'Server running at http://127.0.0.1:3000/' app.out` and `grep -x … \| wc -c` | `1` and `41` |

## B. Port Reference

| Port | Service | Interface | Notes |
|---|---|---|---|
| 3000 | `app.py` (Flask) and `server.js` (Express) | `127.0.0.1` (loopback) | The port is a source literal in both files, with no override. Only one of them can run at a time. `PORT` and `FLASK_RUN_PORT` are ignored. |

There is no other listener, no outbound connection and no health or metrics endpoint — `/health`, `/healthz` and `/metrics` are answered by the catch-all like every other path.

## C. Key File Locations

| Path | Role |
|---|---|
| `app.py` | The deliverable: the whole application in 24 lines |
| `server.js` | The untouched Node source (two GET routes, `app.listen(3000)`) |
| `index.js` | The untouched one-shot Node script that prints one line |
| `package.json` | Node manifest declaring `express: ^5.0.0`; unchanged |
| `README.md` | Run documentation for the Node service only; it does not describe `app.py` |
| `docs/ENV_SETUP.md` | Environment notes for the Node runtime |
| `node_modules/`, `package-lock.json` | Install artefacts of `npm install`; untracked, not delivered |

## D. Technology Versions

| Component | Version | Where it comes from |
|---|---|---|
| Python | 3.13.18 | Host interpreter; the code needs 3.9 or newer |
| Flask | 3.1.3 | Installed package the deliverable imports |
| Werkzeug | 3.1.9 | Resolved by Flask; supplies routing, converters and the development server |
| Jinja2 | 3.1.6 | Resolved by Flask |
| click | 8.5.1 | Resolved by Flask |
| Node.js | v22.24.0 | Host runtime for the Node sources |
| npm | 11.x | Package manager for the Node sources |
| express | 5.3.0 (declared `^5.0.0`) | Installed only when the Node sources are run |

No Python manifest declares these versions; the Flask version is a property of the host.

## E. Environment Variable Reference

No file in the repository reads an environment variable. The values supplied to this project are consumed by nothing, and adding configuration that reads them would contradict the contract's fixed port and constant behaviour.

| Name | Read by | Effect |
|---|---|---|
| `PORT`, `FLASK_RUN_PORT`, `FLASK_APP` | Nothing | Setting them changes nothing; the service still binds `127.0.0.1:3000` |
| `FLASK_DEBUG` | Werkzeug (framework) | Would enable the reloader and the interactive debugger, and re-print the start-up line. Unset by default |
| `PYTHONPYCACHEPREFIX` | CPython | Optional: keeps `__pycache__` outside the checkout |
| `db_host`, `email`, `pwd`, `uname`, `user` | Nothing | Supplied for the project; no code path reads or logs them |

## F. Developer Tools Guide

| Tool | Use here |
|---|---|
| `curl` | Status, content type, byte count, headers and the method matrix. `--path-as-is` sends a target without normalising duplicate slashes |
| `od` | Byte-level verification of the 14-byte body and of the 41-byte start-up line (`od -An -tx1`, `od -c`) |
| `ss` | Confirms the listener address and port: `ss -ltn \| grep ':3000'` |
| `python3 -m py_compile` | Parses and compiles `app.py` without executing it — important, because executing the module starts a server |
| `node --check` | Syntax-checks the Node sources without running them |
| `npm audit --omit=dev` | Reports known vulnerabilities in the production dependency tree |
| a raw socket client | The only way to send `HEAD` and `CONNECT` cleanly; `nc` is not installed on this host |
| headless Chrome | Rendering, console and network inspection. It reaches the service only when the service listens on the host's own interface |

## G. Glossary

- **Catch-all rule** — the single route `/<anypath:path>`, which matches every path because its converter accepts the empty remainder and spans slashes.
- **Converter** — the routing component that turns the matched URL text into a Python value. This project defines `AnyPathConverter` with `regex = ".*"` and `part_isolating = False`.
- **`part_isolating`** — a converter flag: when `False`, the pattern may span path separators, which is why `/a/b/c` reaches one rule instead of three.
- **WSGI** — the Python interface between a web server and this application object; Werkzeug's development server speaks it, and so would a production server such as waitress.
- **`HEAD`** — the same headers as `GET` with no body. The view runs and the framework withholds the payload, so `Content-Length` still reports 14.
- **`OPTIONS` reaching the view** — naming `OPTIONS` in the route's method list displaces the framework's automatic responder, which would otherwise answer with an `Allow` header and no body.
- **Start-up line** — the 40-character sentence `Server running at http://127.0.0.1:3000/`, written once at module level before the port binds; 41 bytes with the newline.
- **Loopback** — the `127.0.0.1` interface, reachable only from the same host. The service binds it, so no other machine can connect.
- **Line-feed target** — a request path that percent-decodes to contain `0x0A`; it cannot match the catch-all's pattern and receives the framework's 404. The one documented exception to the any-path contract.

# np_1512_01-9828a191
Created by Blitzy

An Express service with two plain-text routes. `GET /` answers `Hello, World!` and `GET /good-evening` answers `Good evening`, both with status 200 and `Content-Type: text/plain` on port 3000. `index.js` is a separate script that prints a greeting and exits.

## Requirements

Node.js 18 or newer, the floor the `express` dependency declares, and npm to install it. This repository was verified on Node.js 22.

## Install

    npm install

This installs `express` `^5.0.0`, the only dependency in `package.json`. The install also writes a `package-lock.json`, which the repository does not track.

## Run

    node server.js

The service listens on port 3000 on all interfaces and prints nothing when it starts. It then keeps running in the foreground for as long as it serves, holding the terminal and port 3000, so the prompt does not come back while the service is up: a process that stays running and prints nothing is a successful start. Either start it in the background with `node server.js &`, or leave this terminal to it and run the `curl` checks below in a second terminal. Stop it with Ctrl-C in the terminal serving it, or, if you started it in the background, with `kill %1` in the shell that started it, to release port 3000. `npm start` runs the same command through npm's default start script.

## API

Both routes answer `GET`, read no input and require no credentials.

| Method | Path | Body | Content-Type | Status |
|---|---|---|---|---|
| GET | `/` | `Hello, World!` followed by a newline (14 bytes) | `text/plain` | 200 |
| GET | `/good-evening` | `Good evening` followed by a newline (13 bytes) | `text/plain` | 200 |

Check them with `curl`:

    curl http://127.0.0.1:3000/
    curl http://127.0.0.1:3000/good-evening

Any other path returns Express's default 404, and so does a `POST` to either route. Matching ignores case and a trailing slash, so `/Good-Evening/` still reaches the handler, and a `HEAD` request is answered the same way, without a body.

## Configuration

There is none. The port is the literal `3000` in `server.js`, no file in the repository reads an environment variable, and no `.env` file, secret or credential is needed. `docs/ENV_SETUP.md` records the steps for reproducing the environment on a new machine.

## Deployment

There is no build step: Node runs `server.js` and `index.js` directly, and the committed source is the artefact that runs. Deployment is the same two commands as setup, run on the target host:

    npm install
    node server.js

The repository ships no container definition, service unit or CI pipeline. Run one process per host with port 3000 free: the port is fixed in the source, and a second process on the same host fails with `EADDRINUSE`. Releasing a change means merging it to `main` and restarting the process.

## Project structure

| Path | Purpose |
|---|---|
| `server.js` | Express service: both routes and the listener on port 3000 |
| `index.js` | Standalone script that prints `Welcome to Blitzy` and exits |
| `package.json` | Manifest: name, version and the single `express` dependency |
| `docs/ENV_SETUP.md` | Steps for reproducing the runtime environment |

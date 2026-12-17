# Environment setup

This file records the environment a new developer needs in order to run this repository. It records steps, never values: a configuration is reproduced by following instructions, not by copying one machine's settings, so every example here is a placeholder.

## Environment variables

There are none. No file in the repository reads an environment variable: there is no `process.env` reference in `server.js`, `index.js` or `package.json`, and the checkout contains no `.env` file. Nothing is required, nothing is optional, nothing has a default, and there is no name to set and no value to keep out of version control.

If a variable is ever introduced, record it here with four facts and no value: its name, the file that reads it, whether it is required or optional with its accepted format, and its default when the default is not itself a secret. Write example values as placeholders such as `your-value-here`.

## Runtime

Node.js 18 or newer, the floor the `express` dependency declares, plus npm to install it. This repository was verified on Node.js 22.

## Steps

Steps 1 and 2 prepare the machine; the commands in the remaining steps run from the repository root, in order. The clone needs `git` and the route check needs `curl`, so have both installed before step 2.

- Install Node.js 18 or newer and npm on the machine.
- Clone the repository with `git`.
- Run `npm install`. It installs `express` `^5.0.0`, the only dependency, and writes a `package-lock.json` that the repository does not track.
- Run `node server.js`. The process binds port 3000 on all interfaces and prints nothing, then keeps running in the foreground for as long as it serves: it holds the terminal and port 3000, so the prompt does not come back while the service is up. A process that stays running and prints nothing is a successful start. Either start it in the background with `node server.js &`, or leave this terminal to it and run the next step in a second terminal.
- Confirm both routes answer as expected. `curl -s -o /dev/null -w '%{http_code} %{content_type} %{size_download}\n' http://127.0.0.1:3000/` prints `200 text/plain 14`; the same command against `http://127.0.0.1:3000/good-evening` prints `200 text/plain 13`.
- Stop the process to release the port. There is no shutdown handler, so a request in flight is cut rather than drained.

## What the environment does not provide

No `PORT` override, no bind-address setting, no secret, no data store and no outbound connection: the port is the literal `3000` in `server.js`, and both bodies are string literals in the same file. A second instance on the same host fails with `EADDRINUSE`, so give each host one process.

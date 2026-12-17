# Environment setup

This file records the environment a new developer needs in order to run this repository. It records steps, never values: a configuration is reproduced by following instructions, not by copying one machine's settings, so every example here is a placeholder.

## Environment variables

There are none. No file in the repository reads an environment variable: there is no `process.env` reference in `server.js`, `index.js` or `package.json`, and the checkout contains no `.env` file. Nothing is required, nothing is optional, nothing has a default, and there is no name to set and no value to keep out of version control.

If a variable is ever introduced, record it here with four facts and no value: its name, the file that reads it, whether it is required or optional with its accepted format, and its default when the default is not itself a secret. Write example values as placeholders such as `your-value-here`.

## Runtime

Node.js 18 or newer, the floor the `express` dependency declares, plus npm to install it. This repository was verified on Node.js 22.

## Steps

The steps run in order: steps 1 and 2 prepare the machine, and the commands in steps 3 to 6 run from the repository root.

1. Install Node.js 18 or newer and npm on the machine, and install `git` and `curl` if the machine does not have them: `git` clones the repository in step 2 and `curl` runs the route check in step 5.
2. Clone the repository with `git`.
3. Run `npm install`. It installs `express` `^5.0.0`, the only dependency, and writes a `package-lock.json` that the repository does not track.
4. Run `node server.js`. The process binds port 3000 on all interfaces and prints nothing, then keeps running in the foreground for as long as it serves: it holds the terminal and port 3000, so the prompt does not come back while the service is up. A process that stays running and prints nothing is a successful start. Either start it in the background with `node server.js &`, or leave this terminal to it and run the next step in a second terminal.
5. Confirm both routes answer as expected. `curl -s -o /dev/null -w '%{http_code} %{content_type} %{size_download}\n' http://127.0.0.1:3000/` prints `200 text/plain 14`; the same command against `http://127.0.0.1:3000/good-evening` prints `200 text/plain 13`.
6. Stop the process to release port 3000: press Ctrl-C in the terminal that is running it in the foreground, or, if you started it in the background, run `kill %1` in the shell that started it. There is no shutdown handler, so a request in flight is cut rather than drained.

## What the environment does not provide

No `PORT` override, no bind-address setting, no secret, no data store and no outbound connection: the port is the literal `3000` in `server.js`, and both bodies are string literals in the same file. A second instance on the same host fails with `EADDRINUSE`, so give each host one process.

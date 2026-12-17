---
title: Welcome
requires: [verify:muructl-installed]
---

# Welcome

A `breakpoint()` in a request is the quickest way to find out what the
code is about to do with it. Under a server with worker processes it
is also the quickest way to lose a worker, since pdb has no terminal
to read from. This workshop serves a small shop whose checkout stops
at a breakpoint, and finds out what `muructl run` does with it: the
worker waits for a debugger, the timeouts stand aside, and
`muructl debug attach` opens pdb on the request from the other
terminal. Along the way it compares with `flask run`, `runserver`,
gunicorn and mod_wsgi.

The shop, `checkout.py`, is already in your workspace. Nothing you do
here needs you to type code.

This workshop has an environment of its own with `muructl` installed, at
release 0.1.0a48. Create it first; it takes a minute.

```{environment-create}
:title: Create the workshop environment
```

A development run keeps a data directory for the application, outside
the project and kept from one run to the next. This workshop keeps it
in your workspace, under `muru/state`, so nothing is left behind in
your home directory. The terminals take the place from
`MURU_STATE_DIR`, which this sets.

```{execute-capture}
:id: state-in-workspace
:capture: muru_state_dir
echo "$PWD/muru/state"
```

The environment is on the `PATH` of both terminals below. Check the
version of `muructl` in the terminal on the right.

```{execute}
:id: muructl-version
:session: client
:wait: prompt
muructl --version
```

```{verify}
:id: muructl-installed
:label: muructl is installed, with Muru's state in the workspace
:substrate: shell
:trigger: after:muructl-version
case "$MURU_STATE_DIR" in /*/muru/state) muructl --version ;; *) echo "MURU_STATE_DIR is not set yet. Click the action above that keeps Muru's state in the workspace."; exit 1 ;; esac
```

```{hint}
:title: If port {{ app_port }} is taken on your machine
The shop is served on port {{ app_port }}. If something else already
uses that port, open the Variables dialog from the gear button in the
header of this panel and change `app_port`. Every command in the
workshop uses the new value. Each run also serves a dashboard on port
{{ dashboard_port }}; change `dashboard_port` the same way if that one
is taken.
```

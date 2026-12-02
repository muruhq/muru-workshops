---
title: Welcome
requires: [verify:muructl-installed]
---

# Welcome

A `muructl run` development run reloads on change, and `--https` serves
HTTPS, out of the box for a project of Python files served on
`localhost`. A real project has templates and data files, writes files
of its own, and is reached under other names. This workshop fits both
to such a project with flags, compares them with gunicorn's and
uvicorn's, and the reload ones with Granian's too, along the way, and
then moves the flags into the project so the command line is `muructl
run` again.

The project, a menu of the day in the `menu` directory of your
workspace, is already there. Nothing you do here needs you to type
code.

This workshop has an environment of its own with `muructl` and `trustme`
installed, at Muru release 0.1.0a39. Create it first; it takes a minute.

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
:title: If port {{ app_port }} or {{ https_port }} is taken on your machine
The project is served on port {{ app_port }} and, over HTTPS, on port
{{ https_port }}. If something else already uses either of them, open
the Variables dialog from the gear button in the header of this panel
and change `app_port` or `https_port`. Every command in the workshop
uses the new values. Each run also serves a dashboard on port
{{ dashboard_port }}; change `dashboard_port` the same way if that one
is taken.
```

---
title: The processes
requires: [quiz:daemon-stop, verify:daemon-stopped]
---

# The processes

`muructl status --processes` asks the daemon for every process below
it and lists them as a tree, saying what each one is for. Run it in
the terminal on the right.

```{execute}
:id: show-processes
:session: client
:wait: prompt
muructl status --processes
```

The first line says where the daemon keeps its state, `muru/state` in
your workspace, and the edge's figures follow. Then each process, by
its `ROLE` and `WHAT` it does:

- **`daemon`**, the `user daemon`, decides what runs and tells the
  edge where to send requests, but no request passes through it.

- **`edge`**, a process of its own, is `listening on` port
  {{ app_port }}: it holds the listening socket and every client's
  connection.

- **Each release has a `host`** that imported its code and forked its
  workers. `greeter@r1 serving` has its two workers; `greeter@r2
  retained` has its host and one worker, kept warm.

- **Each release has a `relay`** beside its host, the log relay, which
  writes what the host and the workers print to the release's log, so
  a log that cannot keep up never holds up a request.

The table is cut to the terminal's width: a long `WHAT` ends with an
ellipsis, and the last line names any column left out to fit.

```{quiz}
:id: daemon-stop
question: "`muructl daemon stop`, without options, stops the daemon process. What happens to requests to port {{ app_port }} afterwards?"
options:
  - { text: "They are refused until the daemon is started again", explanation: "The daemon is not on the request path. The edge holds the socket and the connections." }
  - { text: "They are served as before, by the edge and the releases", correct: true }
  - { text: "They queue at the edge until the daemon is back", explanation: "The edge has the routing it was last given and goes on using it. It does not need the daemon to serve." }
explanation: "`muructl daemon stop` detaches: the daemon exits, and the edge and the hosts go on serving. The next `muructl daemon start` takes them over. That is how the daemon is restarted or upgraded without costing a request. `--shutdown` stops everything."
```

You have finished with the daemon. `--shutdown` drains every release,
stops the hosts and the edge, then the daemon.

```{execute}
:id: stop-daemon
:session: client
:wait: prompt
muructl daemon stop --shutdown
```

```{verify}
:id: daemon-stopped
:label: Nothing answers on port {{ app_port }}
:substrate: shell
:trigger: after:stop-daemon
if curl -s -o /dev/null --max-time 2 http://127.0.0.1:{{ app_port }}/; then echo "Something still answers on port {{ app_port }}. Stop the daemon with the action above."; exit 1; fi; echo "The daemon and everything under it have stopped."
```

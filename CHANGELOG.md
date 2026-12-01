# Changelog

## 0.2.1 (2026-11-27)

One finding of the review of 2026-11-26 (item 14; plugins-services F1), a P2: Jenkins was read with your API token for
anyone who asked. The user's decision of 2026-11-26 for reads made with a key: "Page-only".

- **Read again is asked only from its page**: `refresh` is in `PAGE_ONLY_HOOKS` (beside `build` and `unlock`), no
  longer a read anyone here could ask (`READ_HOOKS`). Another plugin's ask and an ask that names no one are refused,
  and liminal-platform asks its login whether you are at the page. It is the one hook that reads, beside a build.
- **The status reads nothing**: `status` and `present`, which anyone on this machine may ask, send Jenkins nothing.
  The status says what Read again found last and when, or "Jenkins at … : not read yet (Read again asks it)", with
  what this machine itself shows (here.py's look, which needs no key and no rights, made 30 s apart at most). Before,
  the status itself read once its 30 s were over, so any program here could have Jenkins asked with your token and be
  handed its jobs, its build queue and its nodes.
- **A build reads anew itself**: asked on the page where Jenkins was read, it reads Jenkins again once it is queued,
  or once it failed (it used to forget what was read, for the status to read anew); a read that cannot be made then
  leaves Jenkins not read, never as it was before the build. A build asked where nothing was read (the command
  line's) reads nothing after it.
- **A reading is its settings' own**: dropped once they name another address, user or token (the login is asked,
  never Jenkins), and forgotten on `settings_changed` and after each step of its container, as before.
- **The command line** reads before it prints: `status` and `jobs` ask Read again first (the command typed is the
  ask).
- Gone with the status's own read: a status waiting for another's read under way, and its "is being read" summary (a
  second Read again still waits 60 s at most, then says so).
- **Unlock…'s words corrected** (the same review, F2): the password is kept and logged nowhere by this plugin, but
  Jenkins itself prints it in its own log when it first starts. The form, the hook's words and the README said
  "logged nowhere".
- Tests: `tests/test_who_asks.py` through the library's App (Read again and a build refused to another plugin and to
  no one, and read from the page; status and present asked by each of them before a read and after: nothing sent; no
  hook left undeclared); the status reading nothing a minute or a day after a read; a reading dropped for other
  settings; this machine looked at 30 s apart at most. Each part taken out once fails one of them.
- Then the user's answers of 2026-11-27 (the review's second pass, 2026-11-30). **What was read is the page's
  alone** ("Their read tables are shown only to the signed-in page"; until then what was read last was part of every
  status): once Jenkins answered, the status carries its version, whether you are signed in, the jobs, queue and
  nodes, the Build… form and Jenkins' words only when it is asked as the page, which liminal-platform 0.42.2 does for
  a person its login shows signed in. Any other asker is given the plain view: its address, what this machine shows,
  when it read, `present`, `valid` and `why` as the page's (the platform attaches and lets go by the last status it
  read, whoever asked), its container's own tables and forms, the three tables without rows, a problem said without
  Jenkins' words; its API facts the same (no version, no user, no trouble's words, no crumb). Before a read, and while
  nothing answers, the two are one. **Its page reads Jenkins as you open it** ("read when you open their page, signed
  in (the page asks once)"): the status names Read again as its `onOpen`. The command line's `status` and `jobs` print
  the page's view. On a platform before 0.42.2 every status is asked as no one: its page shows the plain view and
  reads nothing as it opens. Tests: `tests/test_who_asks.py` (the page's view and the plain one, before a read and
  after, by each asker; a refused token; its onOpen; the command line), and `tests/test_plugin.py` reads as the page;
  each part taken out once fails one of them (14 of 14).

## 0.2.0 (2026-11-25)

Jenkins in a container (Monday list item 34; service-containers-design §5.2, with the user's answers of 2026-11-25:
"Containers only", an agent container beside each server, the setup wizard with its unlock password shown once,
reporting to the makers off, images pinned by digest). Needs liminal-libs>=1.95.0 (ContainedService, 1.94.0; its
agent's secret, set in its own Settings, handed over: 1.95.0 fixed the base refusing it as another plugin's).

- **Built on ContainedService**: Jenkins is installed, started, stopped, restarted, updated, rolled back, exposed,
  removed and its data deleted only as a container, through the container plugin you pick (Docker first), each a plan
  of that plugin's you approve on the page (the platform's dialog, 0.37.0; on an older one, that plugin's page, then
  Carry it out… here). Its page lists where it can run (each container plugin's targets, their fit, why one is not
  offered: not granted, stopped, reached over another address than this machine's), its services and their buttons.
- **Its recipe** (recipe.py): the controller (port 8080, published on every address only when Install… or Expose… says
  so, each plan asking again; its home in a volume; at most 2 GB; `-Dhudson.model.UsageStatistics.disabled=true`), and
  once `JENKINS_AGENT_SECRET` is set (the secret of its node `liminal-agent`), an inbound agent beside it on the same
  network over WebSocket, its secret by environment alone. Linux and Windows Server Core images, each by tag and
  digest; the digests are not read yet (UNREAD), and Install… refuses until a release reads them from Docker Hub.
- **Unlock…** (`unlock`, its page alone): the password of its setup wizard read from its container (hosted_file) and
  shown once, kept nowhere.
- **Its address**: `JENKINS_URL` when set, else its container's port at its here (127.0.0.1: the token goes to this
  machine alone). A Jenkins you installed yourself is found and read as before; how to install one natively is a line,
  not a table. Valid while it can be placed: not answering is a note (`note`), never invalid.
- Known: liminal-libs 1.93.0's ContainerHost refuses a secret its own asker declares as a key (`_check_secrets`), so the
  agent waits for that fix (its test is a strict xfail).
- CI: the workflow is plugin-platform-sqlite's.

## 0.1.0 (2026-11-23)

The first release: Jenkins for the platform, the first plugin of its Continuous Integration section (the user,
2026-11-22: a "Continuous Integration" class of plugins, with Jenkins, GoCD and Buildbot). Needs liminal-libs>=1.66.0
(1.62.0's machines/endpoint.py sends its requests; 1.63.0 reads what it says of its interface; 1.66.0 holds an ask to
its PAGE_ONLY_HOOKS).

- **Present** when Jenkins is installed here or answers at its address; **valid** while it answers (its `X-Jenkins`
  header, or its own refusal of the token: 401 with `Basic realm="Jenkins"`). Installed here (here.py): on Windows its
  service `jenkins` and its state, asked of the service control manager (no process, no administrator's rights), and
  its war file in `%ProgramFiles%\Jenkins`; on Linux its unit `jenkins.service`, its file and its state (`systemctl
  show`), and its war file where the jenkins.io packages put it. Every look is a finder a test stands in for; what a
  look got is put in words apart (`unit_state_of`, `service_state_of`), tested on what systemd and Windows answer.
- **The page**: the address and Jenkins' version (the `X-Jenkins` header of its top page and its `.../api/` pages),
  whether you are signed in and why not, and once Jenkins answers to you three tables, each one GET of its JSON API
  asking with a tree for only what is shown (200 rows at most): its jobs (kind, state, last build, when, Build…; none
  for a multibranch project or an organization folder, whose build would be a scan), its build queue (a job in a
  folder by its full name) and its nodes. Jenkins starting or restarting (503) is said as that; what to do when it is
  installed and does not answer follows its service's or unit's state. A failure is said in words, never raised; what
  was read is kept 30 s, Read again (`refresh`) reads now, and an ask waits 60 s at most for another's read under way.
- **A build** (`build`), asked from the platform's page alone (`PAGE_ONLY_HOOKS`) and confirmed there first, held to
  the address and user the page named (`at`): the job looked at (there, buildable, its parameters), then `POST
  /job/NAME/build` or `/buildWithParameters` (its parameters as typed, `NAME=value&...`, their defaults otherwise),
  with the crumb and its session cookie when Jenkins' CSRF protection issues one; refused in words before anything
  changes for a job not there, disabled, a folder, a multibranch project or an organization folder, for a parameter it
  does not have, and where what answers is not Jenkins. Jenkins' answer is said: queued, the same build already
  waiting (303), or none queued (302 back to the job).
- **Settings** through the login alone: `JENKINS_URL` (`http://127.0.0.1:8080` unless set), `JENKINS_USER`,
  `JENKINS_TOKEN` (an API token, a secret; Jenkins CLI's `JENKINS_USER_ID` and `JENKINS_API_TOKEN` read too). The
  token goes to `JENKINS_URL` alone, over https or to this machine, and there only once an unsigned first ask was
  answered with `X-Jenkins`, while every answer since has been; no redirect is followed; the token, its header, a crumb
  and a session cookie are taken out of every word said before any is cut, and never printed, logged or returned. A
  Jenkins started by hand from an environment that holds the token hands it to its builds: the page says to start one
  without it.
- **How to install Jenkins**, said when it is not here (from jenkins.io, read 2026-11-22: Java 21 or 25; Jenkins'
  Windows installer and the JENKINS_HOME it chooses; the apt and rpm LTS repositories): this release installs, starts
  and stops nothing.
- **Its API** (plugin API 2.2, apis.py): Jenkins' remote access API (14 parts, 21 calls, 7 of them made, the two
  builds writes), Windows' service control manager and systemd's systemctl, every address read on 2026-11-22;
  `api_facts()` asks nothing.
- `python -m plugin_platform_jenkins status | jobs | build JOB [NAME=value&...]`.
- Tests: nothing runs, connects or looks at this machine for real (a guard fails any test that does); Jenkins and the
  install are stand-ins, answering as Jenkins does (a refused token's 401 without `X-Jenkins`, a multibranch project's
  scan, a repeated build's 303, a vetoed build's 302, the loading page's 503); the contract, the Internal API tab's
  rules and the cards' own checks hold.

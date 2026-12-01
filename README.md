# plugin-platform-jenkins

0.2.0 (liminal-libs 1.94.0's ContainedService): Jenkins runs only as containers, each change a plan of the container
plugin's that you approve on the page. Install… puts Jenkins' controller (and, once `JENKINS_AGENT_SECRET` is set, an
inbound agent) in containers through the container plugin you pick; Unlock… shows its setup wizard's password once
(this plugin keeps and logs it nowhere; Jenkins itself prints it in its own log when it first starts).
The native install steps below describe a Jenkins of your own, which is still found and read; this plugin installs
nothing natively.

Jenkins for Liminal: whether Jenkins is installed here or answers at its address, its version, and once it answers to
you its jobs, build queue and nodes; a job's build asked once the platform's page has confirmed it.

The user's words (2026-11-22): a new class of plugins, "Continuous Integration", with three of them: Jenkins, GoCD and
Buildbot. This is the first.

## What it does

A machine plugin of the platform (`liminal_libs.machines.MachinePlugin`, plugin API 2.2), drawn under the platform's
Continuous Integration plugins (`SECTION = "ci"`; a platform that does not draw that section yet keeps it under
Machine plugins), its icon Jenkins' mark (`ICON = "jenkins"`, once the library's icons.js draws it; the generic plug
until then).

- **Installed here** (here.py), looked at without asking Jenkins: on Windows its service (`jenkins`, as Jenkins'
  installer makes it) and its state, asked of the service control manager (no process, no administrator's rights),
  and its war file in `%ProgramFiles%\Jenkins`; on Linux its systemd unit (`jenkins.service`), its file where the
  jenkins.io packages put it and its state (`systemctl show`, a read that ends: said as not known where systemd does
  not run), and its war file (`/usr/share/java/jenkins.war`, and `/usr/share/jenkins` and `/usr/lib/jenkins` for older
  packages). On any other system only its address says whether it is there.
- **Its address and version**: Jenkins at `JENKINS_URL` (`http://127.0.0.1:8080` unless set), its version from the
  `X-Jenkins` header of its top page and its `.../api/` pages (the remote access API's own words: a refused token's
  401 and the 503 of Jenkins starting carry none). Something answering there without that header is said not to be
  Jenkins, and is sent no token. Jenkins' own refusal of the token (HTTP 401 with `WWW-Authenticate: Basic
  realm="Jenkins"`) is said as that, and Jenkins starting or restarting (HTTP 503) as that.
- **Once it answers to you**, three tables, each one GET of Jenkins' JSON API with a tree naming only what is shown
  (200 rows at most): **Jobs** (each one's kind, state as its colour says it and whether it builds now, its last
  build's number and result, when it started and how long it took, and Build…), **Build queue** (each waiting build,
  by its job's full name when that is in a folder: since when, why in Jenkins' words, blocked, stuck or waiting for an
  executor) and **Nodes** (online, offline or taken offline and why, its executors and how many are busy, its labels).
  A folder is listed, its jobs not yet; a multibranch project or an organization folder is listed without Build…,
  since its build would be a scan of its branches or repositories.
- **A build** (`build`), asked from the platform's page alone (`PAGE_ONLY_HOOKS`: another plugin's ask is refused),
  through a form the page confirms first, which names where and as whom (its `at`: a build is refused when the
  settings name another by then): the job is looked at (there, buildable, its parameters), then `POST
  /job/NAME/build`, or `/buildWithParameters` for a job with parameters (their defaults unless typed, as `NAME=value`
  pairs joined by `&`, sent form-encoded), with Jenkins' crumb when its CSRF protection issues one
  (`/crumbIssuer/api/json`, sent in its request field with the session cookie it came with; a request authenticated
  with an API token is exempt, and the crumb does it no harm). Refused in words, before anything changes, for a job not
  there, disabled or no job at all (a folder; a multibranch project or an organization folder), for a parameter the job
  does not have, and where what answers is not Jenkins. Jenkins' answer is said as it is: queued (201, its queue item
  said), the same build already waiting and this ask folded into it (303 from `/buildWithParameters`), or nothing
  queued (302 back to the job's own page: a queue decision of one of its plugins refused it). A parameter's value is
  never said.
- **When Jenkins is not here**: the page says how to install it, from Jenkins' own pages (read 2026-11-22), for
  Windows (a Java 21 or 25, Jenkins' Windows installer of the LTS line, its unlock password from the JENKINS_HOME the
  installer chose, an API token) and Linux (the jenkins.io apt or rpm LTS repository, OpenJDK 21, `systemctl enable`
  and `start`, in a WSL distribution systemd first). This release installs, starts and stops nothing; when Jenkins is
  installed but does not answer, the page says what to do by its service's or its unit's state (stopped, starting,
  paused, masked, failed or restarting after a failure; another port when it runs).

It is valid while Jenkins answers at its address (signed in or not); not valid, the page shows why and, when Jenkins is
not installed here, how to install it. Nothing runs on its own: the plugin holds no thread and no process between asks,
and forgets what it read when detached. Since 0.2.1 it reads Jenkins only when you ask Read again on its page, or a
build there (Who may ask, next).

## Who may ask

Since 0.2.1 (the review of 2026-11-26, F1; the user's "Page-only" for reads made with a key): **Read again**
(`refresh`) is the one hook that reads Jenkins, beside a build, which reads anew what was read before it. Both are
asked only from the plugin's page (`PAGE_ONLY_HOOKS`): another plugin's ask and an ask that names no one are refused,
and liminal-platform asks its login whether you are at the page. A read sends your API token, and what comes back is
what Jenkins shows to you: its jobs, its build queue, its nodes. `present` and `status`, which anyone on this machine
may ask, send Jenkins nothing: the status says what Read again found last, and when, or that Jenkins was not read yet.

What follows from it:

- Nothing is read until you ask: the plugin reads nothing on its own, and what its page shows is as old as its "read
  at" says. (Before 0.2.1 the status read again once 30 s were over, for whoever asked it.)
- Before any read the page still says what this machine itself shows (its service or unit and its state, its war
  file: no key and no rights are needed for that look, which is made 30 s apart at most), where Jenkins would be asked
  and as whom, and what is wrong with the settings.
- After a build asked on the page, queued or failed, Jenkins is read anew by the build itself, so the page shows
  the queue as it is then; when that read cannot be made, the page says not read yet rather than what it showed
  before the build.
- A reading is dropped once the settings name another address, user or token (the login is asked, never Jenkins),
  and forgotten when the platform's Settings… kept its settings and after each step of its container.
- What was read is its page's alone (the user, 2026-11-27: "Their read tables are shown only to the signed-in page").
  Once Jenkins answered, the status carries its version, whether you are signed in, the jobs, build queue and nodes,
  the Build… form and Jenkins' own words only when it is asked as the page: liminal-platform 0.42.2 asks so for a
  person its login shows signed in. Anyone else (another plugin, a program on this machine, a browser no one is signed
  in at) is given the plain view: its address, what this machine shows of it, when it read, `present`, `valid` and
  `why` as the page's, its container's own tables and forms (Unlock… among them), and nothing Jenkins answered (the
  three tables without rows, a problem said without Jenkins' words); its API facts the same (its requests and the last
  answer's status and time, no version and no user). Before a read, and while nothing answers, the two are one.
- Its page reads Jenkins as you open it (the user, 2026-11-27: "read when you open their page, signed in (the page
  asks once)"): the status names Read again as its `onOpen`, which liminal-platform 0.42.2 asks once each time a
  person signed in opens the page or loads it again.
- On a platform before 0.42.2 every status is asked as no one: its page shows the plain view, and nothing is read as
  it opens; Read again reads, and what it found shows once the platform is 0.42.2.
- From the command line, `status` and `jobs` read first: the command typed is the ask, and they print the page's view.

## Its settings

Read through the plugin's login alone (the platform's EnvironmentLogin today, the login app's pairs once it is bound;
no settings file):

- `JENKINS_URL`: where Jenkins answers, `http://127.0.0.1:8080` unless set, with the path it runs under if it has one
  (`http://127.0.0.1:8080/jenkins`).
- `JENKINS_USER`: your Jenkins user ID (or Jenkins CLI's own `JENKINS_USER_ID`).
- `JENKINS_TOKEN` (a secret): an API token of that user (your name, top right › Security › API Token › Add new
  Token), never your password (or Jenkins CLI's own `JENKINS_API_TOKEN`).

An address is asked unsigned first (`GET /api/json?tree=quietingDown`). Jenkins answers that with `X-Jenkins` (a 200,
or its 403 to anyone not signed in), and only then does the token go, in an HTTP basic authorization header, with the
asks after it, while every answer since has carried the header: an answer without it, or none at all, ends that, and
the next ask goes unsigned again, as it does after new settings. The token goes to `JENKINS_URL` alone, and only over
https or to this machine (127.0.0.1, localhost, ::1): over plain http to another machine it is not sent, Jenkins is
read as no one, and the page says why. Over plain http to this machine, any local process that answers with
`X-Jenkins` can still take the token: only https rules that out. No redirect is followed: one is said in words, where
it pointed without its query (a build's 303 to its queue item and its 302 back to its job are its answer, still not
followed). The token, its header's encoding, a crumb and a session cookie are taken out of every word the plugin says,
before any word is cut; none is ever printed, logged or returned by it.

Where the platform's login keeps the settings today (your user environment variables), every program you start
inherits them: a Jenkins you start by hand from that environment hands the token to every build on its built-in node,
and a job that prints its environment shows it in its log. The page says to start one where they are not set; the
login app's pairs, once the platform binds them, keep the token out of the environment.

Every request waits 5 s for each socket operation and reads 4 MB of an answer at most, its body whole within 10 s
(its status line and headers have no bound of their own beyond each receive's 5 s: one ask that finds another's read
under way waits for it 60 s at most, then answers with what was read last).

## Its API

What it attaches to, as its page shows it (plugin API 2.2: `apis.py`, every address read on its maker's pages on
2026-11-22):

- **Jenkins remote access API** (the Jenkins project): the
  [remote access API](https://www.jenkins.io/doc/book/using/remote-access-api/),
  [authenticating scripted clients](https://www.jenkins.io/doc/book/system-administration/authenticating-scripted-clients/),
  [CSRF protection](https://www.jenkins.io/doc/book/security/csrf-protection/), the javadoc of the objects it reads
  ([Job](https://javadoc.jenkins.io/hudson/model/Job.html), [Run](https://javadoc.jenkins.io/hudson/model/Run.html),
  [BallColor](https://javadoc.jenkins.io/hudson/model/BallColor.html),
  [Queue.Item](https://javadoc.jenkins.io/hudson/model/Queue.Item.html),
  [ComputerSet](https://javadoc.jenkins.io/hudson/model/ComputerSet.html),
  [Computer](https://javadoc.jenkins.io/hudson/model/Computer.html),
  [CrumbIssuer](https://javadoc.jenkins.io/hudson/security/csrf/CrumbIssuer.html)), the installing guides for
  [Windows](https://www.jenkins.io/doc/book/installing/windows/) and
  [Linux](https://www.jenkins.io/doc/book/installing/linux/), the
  [Java support policy](https://www.jenkins.io/doc/book/platform-information/support-policy-java/), the
  [LTS changelog](https://www.jenkins.io/changelog-stable/). Fourteen parts, six used; twenty-one calls, the seven it
  makes each named with what it makes it for (two of them writes: the builds).
- **Windows service control manager** (Microsoft): OpenSCManagerW, OpenServiceW, QueryServiceStatus and
  CloseServiceHandle used; StartServiceW and ControlService not.
- **systemd's systemctl**: `systemctl show jenkins.service` used; start, stop and enable not.

`api_facts()` says what it learned while it ran, asking nothing: Jenkins' address, version and whether you were
signed in as last read, its requests and their last answer, whether its CSRF protection issued a crumb at the last
build, and what was found installed here. `LIMINAL_VENDOR_PAGES=1 pytest tests/test_apis.py` checks that every address
on the cards still answers.

## Its hooks

`present` (installed here, placed in a container, or answering when last read) and `status` (the summary, the facts,
`tables`, `forms`, `actions`, as last read), which ask Jenkins nothing; `refresh()` (Jenkins read now: asked from its
page alone since 0.2.1, its `PAGE_ONLY_HOOKS`) and `build(job, parameters, at)` (a change, asked from its page alone,
once confirmed there; `at` is where and as whom the page named). Needs liminal-libs 1.66.0 or later, which holds an ask
to `PAGE_ONLY_HOOKS`.

## From the command line

```
python -m plugin_platform_jenkins status
python -m plugin_platform_jenkins jobs
python -m plugin_platform_jenkins build app
python -m plugin_platform_jenkins build deploy "BRANCH=main&DRY_RUN=true"
```

The settings are this shell's environment variables there; typing `build` is its confirmation, and `status` and
`jobs` read Jenkins before they print (0.2.1).

## Not in this release

Jenkins installed, started or stopped from here; a folder's jobs listed; a multibranch project's or an organization
folder's scan; a build's log, its stop, a queue item's cancel, a node taken offline; and Jenkins' mark in the library's
icons.js (the tray and the plugin's page show the generic plug until then).

"""Who may ask the plugin's read (0.2.1; the review of 2026-11-26, F1; the user, 2026-11-26, for reads made with a
key: "Page-only"). Read again (`refresh`) sends your API token to Jenkins and answers with what Jenkins shows to you
(its jobs, its build queue, its nodes): it is asked only from its page (PAGE_ONLY_HOOKS, as liminal-libs'
apps/asking.py and liminal-platform read them). Another plugin's ask is refused, and so is an ask that names no one;
over HTTP the platform also asks its login whether you are at the page. `present` and `status` are anyone's, and ask
Jenkins nothing. Before 0.2.1 `refresh` was a read anyone here could ask, and the status itself read once its 30 s were
over: any program on this machine could have Jenkins asked with your token. Asked through the library's own App (its
ask names who asks as the platform's does), over the stand-in Jenkins and finders: nothing is sent anywhere."""
from __future__ import annotations

import pytest

pytest.importorskip("liminal_libs.apps.asking", reason="no hook is asked only from its page before liminal-libs 1.66.0")

from liminal_libs import internal  # noqa: E402 - after the skip, as each of these
from liminal_libs.apps import App, asking  # noqa: E402
from liminal_libs.machines import standins  # noqa: E402
from liminal_libs.machines.plugin import MachinePlugin  # noqa: E402
from plugin_platform_jenkins import MACHINE, SHOWN, TROUBLE, UNREAD, JenkinsPlugin  # noqa: E402
from stand_ins import BASE, NOW, TOKEN, USER, WAR, Clock, FakeFinders, FakeJenkins, basic  # noqa: E402

OPEN_READS = ("present", "status")  # the contract's own two: anyone's, and they ask Jenkins nothing
PAGE_READS = ("refresh",)  # the one that reads Jenkins with your token
NOT_READ = f"Jenkins at {BASE}: {UNREAD}"


class Neighbour(MachinePlugin):
    """Another plugin of the platform, asking Jenkins' through its app as any plugin may (the MCP plugin for a local
    agent, say)."""

    name, title = "neighbour", "Neighbour"

    def wants(self, hook, *args):
        """Not a hook: one of Jenkins' asked through the app."""
        return self.app.ask("jenkins", hook, *args)


class Platform(App):
    """The library's App asking as the platform does: from its page's route, the page named in so many words, or from
    its own code, no one named."""

    NAME, TITLE, ICON = "platform", "Platform", "chip"
    once = True

    def from_page(self, hook, *args):
        with asking.asking(asking.PAGE):
            return self.ask("jenkins", hook, *args)

    def on_its_own(self, hook, *args):
        return self.ask("jenkins", hook, *args)


@pytest.fixture
def attached():
    """The plugin over the stand-in Jenkins (installed here, as the stand-in finders say), attached with another
    plugin to an app whose login holds its user and token; let go after."""
    web = FakeJenkins()
    plugin = JenkinsPlugin(finders=FakeFinders(service="running", files=(WAR,)), transport=web, clock=Clock(),
                           wall=lambda: NOW)
    neighbour = Neighbour()
    app = Platform(log=lambda m: None, login=standins.login({"JENKINS_USER": USER, "JENKINS_TOKEN": TOKEN}))
    app.attach(plugin)
    app.attach(neighbour)
    yield app, plugin, neighbour, web
    app.detach(neighbour.name)
    app.detach(plugin.name)


def test_read_again_is_said_to_be_asked_only_from_its_page():
    assert "refresh" in internal.page_only(MACHINE) and internal.problems(MACHINE) == []
    for hook in PAGE_READS:
        assert asking.refusal(MACHINE, hook, asking.PAGE) == ""
        assert asking.refusal(MACHINE, hook, "neighbour") == (f"jenkins's {hook} is asked only from its page, "
                                                              "never by another plugin: neighbour asked it.")
        assert asking.refusal(MACHINE, hook, None).endswith("This ask names no asker: neither the page nor a plugin.")
    for hook in OPEN_READS:
        assert {asking.refusal(MACHINE, hook, who) for who in (asking.PAGE, "neighbour", None)} == {""}


def test_another_plugin_or_no_one_cannot_have_jenkins_asked_and_the_page_can(attached):
    """F1: any program on this machine could ask `refresh`, or a `status` older than 30 s, and have Jenkins asked with
    your token. Now Read again is refused to a plugin and to no one, and the status and present they may ask send
    nothing, before a read and after it."""
    app, plugin, neighbour, web = attached
    for ask in (neighbour.wants, app.on_its_own):
        with pytest.raises(asking.AskRefused, match="jenkins's refresh is asked only from its page"):
            ask("refresh")
    for ask in (neighbour.wants, app.on_its_own, app.from_page):  # the two anyone may ask: nothing sent
        assert ask("present") is True  # installed here, as this machine shows: no asking needed
        st = ask("status")
        assert st["valid"] is True and st["summary"] == NOT_READ and "jobs" not in st and "version" not in st
        assert [t["rows"] for t in st["tables"] if t["title"] == "Jobs"] == [[]]
        assert not any(f["id"] == "build" for f in st["forms"])
    assert web.asked == []
    said = app.from_page("refresh")  # the same ask from its page: Jenkins is read
    assert said["ok"] and said["said"] == f"Jenkins 2.580.2 read at {BASE} now: 5 jobs"
    asked = len(web.asked)
    assert asked == 4 and web.asked[-1][2]["Authorization"] == basic(USER, TOKEN)
    for ask in (neighbour.wants, app.on_its_own, app.from_page):  # still nothing asked; the page alone sees it
        assert ask("status").get("signedIn") == ("as alice" if ask == app.from_page else None)
        assert ask("present") is True
    assert len(web.asked) == asked


def test_a_build_asked_from_the_page_reads_anew_and_no_one_else_has_it_asked(attached):
    """The other ask that reads: a build, the page's alone since 0.1.0. Asked there once Jenkins was read, it reads
    Jenkins anew itself (the page's status reads nothing); another plugin's and no one's are refused before anything
    is sent."""
    app, plugin, neighbour, web = attached
    app.from_page("refresh")
    asked = len(web.asked)
    for ask in (neighbour.wants, app.on_its_own):
        with pytest.raises(asking.AskRefused, match="jenkins's build is asked only from its page"):
            ask("build", "app")
    assert len(web.asked) == asked and web.built == []
    assert app.from_page("build", "app")["said"] == "a build of app is queued (queue item 101)"
    assert [m for m, _ in web.paths()[asked:]] == ["GET", "GET", "POST", "GET", "GET", "GET"]
    assert app.from_page("status")["signedIn"] == "as alice" and len(web.asked) == asked + 6
    assert "signedIn" not in neighbour.wants("status")  # what was read is the page's alone (0.2.1)


SAME = ("present", "valid", "why", "address", "installed", "readAt", "actions", "onOpen")  # the page's, in the plain view
READ = ("2.580.2", "alice", "app (Freestyle", "deploy", "Build a job", "executors busy")  # what Jenkins answered
READ_TABLES = ("Jobs", "Build queue", "Nodes")


def facts_of(plugin, who):
    """Its facts as `who` is given them (the platform reads them under the asker of its page's draw)."""
    with asking.asking(who):
        return plugin.api_facts()


def test_what_it_read_is_shown_to_its_page_alone(attached):
    """0.2.1 (the user, 2026-11-27: "Their read tables are shown only to the signed-in page"): once Jenkins answered,
    the status of every asker but the page is the plain view: its address, what this machine shows, when it read,
    `present`, `valid` and `why` as the page's, its container's own tables and forms, and nothing Jenkins answered (not
    its version, who is signed in, a job, a count, the Build… form or its words); its facts the same. Before a read the
    views are one."""
    app, plugin, neighbour, web = attached
    views = [ask("status") for ask in (app.from_page, neighbour.wants, app.on_its_own)]
    assert views[0] == views[1] == views[2] and views[0]["summary"] == NOT_READ  # nothing read: one view
    app.from_page("refresh")
    page = app.from_page("status")
    assert page["version"] == "2.580.2" and page["signedIn"] == "as alice" and page["tables"][0]["rows"]
    assert any(f["id"] == "build" for f in page["forms"]) and "alice" in str(facts_of(plugin, asking.PAGE))
    for ask, who in ((neighbour.wants, "neighbour"), (app.on_its_own, None)):
        plain = ask("status")
        assert {k: plain.get(k) for k in SAME} == {k: page.get(k) for k in SAME}
        assert plain["summary"] == f"Jenkins at {BASE}: what Read again found is {SHOWN}" and "problem" not in plain
        assert not {"version", "signedIn", "jobs", "queue", "nodes"} & set(plain)
        read = [t for t in plain["tables"] if t["title"] in READ_TABLES]
        assert len(read) == 3 and all(t["rows"] == [] and t["empty"] == f"What it read is {SHOWN}." and
                                      "actions" not in t and t["note"] == f"at {BASE}" for t in read)
        assert [t for t in plain["tables"] if t["title"] not in READ_TABLES] == [
            t for t in page["tables"] if t["title"] not in READ_TABLES]  # its container's own
        assert [f for f in plain["forms"]] == [f for f in page["forms"] if f["id"] != "build"]
        said = facts_of(plugin, who)
        for word in READ:
            assert word not in str(plain) and word not in str(said), word
        assert "Requests" in str(said) and "Signed in" not in str(said) and "Version" not in str(said)


def test_a_refused_token_is_said_to_anyone_but_in_jenkins_words_to_its_page_alone(attached):
    app, plugin, neighbour, web = attached
    web.token = "another"  # Jenkins refuses the token set
    app.from_page("refresh")
    page, plain = app.from_page("status"), neighbour.wants("status")
    assert page["problem"] and plain["problem"] == TROUBLE and page["problem"] not in str(plain)
    assert plain["valid"] is page["valid"] and plain["why"] == page["why"] and plain["present"] is page["present"]


def test_its_page_reads_it_as_it_opens(attached):
    """0.2.1 (the user, 2026-11-27: "read when you open their page, signed in (the page asks once)"): its status
    names Read again as the hook its page asks once as a person signed in opens it (liminal-platform 0.42.2 gives it to
    that page alone, and asks it as every hook is asked)."""
    app, plugin, neighbour, web = attached
    assert app.from_page("status")["onOpen"] == {"hook": "refresh"}
    assert "refresh" in internal.page_only(MACHINE) and web.asked == []  # naming it reads nothing


def test_its_command_line_prints_the_page_s_view(attached, capsys):
    """The command typed is the page's ask (a shell names no one): `status` and `jobs` print what the page is given."""
    import json

    import plugin_platform_jenkins.__main__ as cli

    app, plugin, neighbour, web = attached
    real, cli.MACHINE = cli.MACHINE, plugin
    try:
        assert asking.asker() is None and cli.main(["status"]) == 0
        assert json.loads(capsys.readouterr().out)["version"] == "2.580.2"
        assert cli.main(["jobs"]) == 0 and "  app (Freestyle project)  succeeded" in capsys.readouterr().out
    finally:
        cli.MACHINE = real


def test_its_own_code_is_not_an_ask(attached):
    """The command line and a test call the plugin's code themselves: not an ask, so no asker is named and none is
    needed."""
    app, plugin, neighbour, web = attached
    assert asking.asker() is None
    assert plugin.refresh()["ok"] and len(web.asked) == 4


def test_no_hook_is_left_undeclared():
    """Closed by default (liminal-libs 1.107.0): every hook it answers says who may ask it, so none is left to the
    default and the library's conformance has no warning. Read from its words, so it holds on an older library."""
    from liminal_libs.sources import conformance

    said = {h for word in ("READ_HOOKS", "SERVICE_HOOKS", "PLUGIN_ONLY_HOOKS", "PAGE_ONLY_HOOKS")
            for h in internal.declared(MACHINE, word)}
    own = [h for h in MACHINE.interface()["hooks"] if h not in ("setup", "run", "scan")]
    assert own and [h for h in own if h not in said] == []
    assert set(PAGE_READS) <= set(internal.declared(MACHINE, "PAGE_ONLY_HOOKS"))
    assert not set(PAGE_READS) & set(internal.declared(MACHINE, "READ_HOOKS"))  # not opened again as a read
    warnings = getattr(conformance, "warnings", None)  # liminal-libs 1.107.0
    assert warnings is None or warnings(MACHINE) == []

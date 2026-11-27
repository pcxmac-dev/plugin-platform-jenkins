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
from plugin_platform_jenkins import MACHINE, UNREAD, JenkinsPlugin  # noqa: E402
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
    for ask in (neighbour.wants, app.on_its_own, app.from_page):  # what the page read last, and still nothing asked
        assert ask("status")["signedIn"] == "as alice" and ask("present") is True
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
    assert neighbour.wants("status")["signedIn"] == "as alice" and len(web.asked) == asked + 6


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

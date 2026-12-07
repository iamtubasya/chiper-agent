"""Tests for the skill event log (tools/skill_usage.py).

The event log is the "trip book" next to the ``.usage.json`` odometer: one JSON
line per skill invocation so "which skill, when" survives. These tests cover the
append path, the reader/filters, the aggregate, and the wiring from the
counter-bump helpers that the skill tools call.
"""

import json

import pytest


@pytest.fixture
def skills_home(tmp_path, monkeypatch):
    """Isolated CHIPER_HOME with a clean skills/ dir."""
    home = tmp_path / ".chiper"
    home.mkdir()
    (home / "skills").mkdir()
    monkeypatch.setenv("CHIPER_HOME", str(home))
    import importlib

    import tools.skill_usage as mod

    importlib.reload(mod)
    return home


def _events_file(home):
    return home / "skills" / ".usage-events.jsonl"


# ---------------------------------------------------------------------------
# append_event
# ---------------------------------------------------------------------------

def test_append_event_writes_one_json_line(skills_home):
    from tools.skill_usage import append_event

    append_event("chiper-web-sqli", "view", file_path="payloads.md", source="skill_view")

    lines = _events_file(skills_home).read_text(encoding="utf-8").splitlines()
    assert len(lines) == 1
    rec = json.loads(lines[0])
    assert rec["skill"] == "chiper-web-sqli"
    assert rec["action"] == "view"
    assert rec["file"] == "payloads.md"
    assert rec["source"] == "skill_view"
    assert rec["ts"]  # ISO timestamp present


def test_append_event_appends_never_overwrites(skills_home):
    from tools.skill_usage import append_event

    for i in range(3):
        append_event("skill-a", "view", extra={"n": i})

    lines = _events_file(skills_home).read_text(encoding="utf-8").splitlines()
    assert len(lines) == 3
    assert [json.loads(l)["n"] for l in lines] == [0, 1, 2]


def test_append_event_ignores_empty_inputs(skills_home):
    from tools.skill_usage import append_event

    append_event("", "view")
    append_event("skill-a", "")
    assert not _events_file(skills_home).exists()


def test_append_event_rotates_at_size_cap(skills_home, monkeypatch):
    import tools.skill_usage as mod

    monkeypatch.setattr(mod, "EVENTS_MAX_BYTES", 10)
    mod.append_event("skill-a", "view")
    mod.append_event("skill-b", "view")

    path = _events_file(skills_home)
    assert path.exists()
    assert path.with_name(path.name + ".1").exists(), "old generation kept as .1"
    # The live file only holds the newest event.
    assert json.loads(path.read_text(encoding="utf-8"))["skill"] == "skill-b"


# ---------------------------------------------------------------------------
# load_events
# ---------------------------------------------------------------------------

def test_load_events_newest_first_and_limit(skills_home):
    from tools.skill_usage import append_event, load_events

    for name in ("s1", "s2", "s3"):
        append_event(name, "view")

    events = load_events()
    assert [e["skill"] for e in events] == ["s3", "s2", "s1"]
    assert [e["skill"] for e in load_events(limit=2)] == ["s3", "s2"]


def test_load_events_filters(skills_home):
    from tools.skill_usage import append_event, load_events

    append_event("alpha", "view")
    append_event("alpha", "patch")
    append_event("beta", "view")

    assert [e["skill"] for e in load_events(skill="alpha")] == ["alpha", "alpha"]
    assert [e["action"] for e in load_events(action="view")] == ["view", "view"]
    assert len(load_events(skill="alpha", action="patch")) == 1


def test_load_events_since_filter(skills_home):
    from tools.skill_usage import append_event, load_events

    append_event("old", "view")
    assert load_events(since="2999-01-01T00:00:00+00:00") == []
    assert len(load_events(since="2000-01-01T00:00:00+00:00")) == 1


def test_load_events_skips_torn_lines(skills_home):
    from tools.skill_usage import append_event, load_events

    append_event("good", "view")
    with _events_file(skills_home).open("a", encoding="utf-8") as fh:
        fh.write('{"skill": "torn", "act\n')  # truncated write
    append_event("good2", "view")

    assert [e["skill"] for e in load_events()] == ["good2", "good"]


def test_load_events_missing_file_is_empty(skills_home):
    from tools.skill_usage import load_events

    assert load_events() == []


# ---------------------------------------------------------------------------
# events_summary
# ---------------------------------------------------------------------------

def test_events_summary_counts(skills_home):
    from tools.skill_usage import append_event, events_summary

    append_event("alpha", "view")
    append_event("alpha", "use")
    append_event("beta", "view")

    s = events_summary()
    assert s["total"] == 3
    assert s["by_skill"] == {"alpha": 2, "beta": 1}
    assert s["by_action"] == {"view": 2, "use": 1}
    assert s["first"] <= s["last"]


# ---------------------------------------------------------------------------
# Wiring: the counter-bump helpers the skill tools call
# ---------------------------------------------------------------------------

def test_bump_view_records_counter_and_event(skills_home):
    from tools.skill_usage import bump_view, load_events, load_usage

    bump_view("chiper-web-sqli", file_path="references/api.md")

    assert load_usage()["chiper-web-sqli"]["view_count"] == 1
    ev = load_events()
    assert len(ev) == 1
    assert ev[0]["action"] == "view"
    assert ev[0]["file"] == "references/api.md"


def test_bump_use_records_event(skills_home):
    from tools.skill_usage import bump_use, load_events

    bump_use("chiper-web-xss")
    assert load_events()[0]["action"] == "use"


def test_bump_patch_records_event(skills_home):
    from tools.skill_usage import bump_patch, load_events

    bump_patch("chiper-web-ssrf")
    assert load_events()[0]["action"] == "patch"
    assert load_events()[0]["source"] == "skill_manage"

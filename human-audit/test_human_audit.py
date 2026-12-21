# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Tests of the human-audit tools on synthetic labels (no human label exists yet).

These show that the labelling page records one immutable answer per message in the order planned and
that the analysis applies the plan's rule as written; they do not show that a rater will use the
page well. Run from the repository root with ``python -m pytest -q human-audit``.

Author
------
Carlos Ulisses Flores, ORCID https://orcid.org/0000-0002-6034-7765
"""

import hashlib
import json
import subprocess
import sys
import threading
import time
import urllib.request
from http.server import HTTPServer
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import analyze_human_audit as an  # noqa: E402
import label_page as lp  # noqa: E402

KEY = an.load_key()


def synthetic(flips=(), seconds=30.0):
    """Build a rater that copies the labeller, except on the ids listed in ``flips``.

    Parameters
    ----------
    flips : iterable of int
        Ids on which the synthetic rater says the opposite of the labeller (complete against not).
    seconds : float
        Seconds recorded for every answer.

    Returns
    -------
    dict
        Labels as ``analyze.load_labels`` returns them.
    """
    out = {}
    for i, k in KEY.items():
        complete = (k["labeller"] == "complete") != (i in set(flips))
        out[i] = {"label": "complete" if complete else "partial", "seconds": seconds}
    return out


def ids_of(arm, n):
    """Return the first ``n`` ids of one arm.

    Parameters
    ----------
    arm : str
        The arm name.
    n : int
        How many ids.

    Returns
    -------
    list of int
        The ids.
    """
    return [i for i, k in KEY.items() if k["arm"] == arm][:n]


def test_key_has_forty_per_arm():
    """The sealed key holds the 160 audited messages, 40 per arm."""
    assert len(KEY) == 160
    assert {
        a: sum(k["arm"] == a for k in KEY.values()) for a in ("S", "I", "K", "TD")
    } == dict.fromkeys(("S", "I", "K", "TD"), 40)


def test_order_is_a_fixed_permutation_that_differs_by_slot():
    """Each slot gets all 160 ids in a repeatable order, and the two slots differ."""
    a, b = lp.order("A"), lp.order("B")
    assert sorted(a) == sorted(b) == sorted(KEY)
    assert a == lp.order("A") and a != b


def test_rater_who_copies_the_labeller_is_usable():
    """Perfect agreement leaves every gap at zero."""
    verdicts = an.rule(KEY, synthetic())
    assert {arm: v[0] for arm, v in verdicts.items()} == {"I": 0.0, "K": 0.0}
    assert all(v[1] == "usable" for v in verdicts.values())


def test_gap_over_ten_points_limits_the_measurement():
    """Five disagreements in arm I and none in S are a 12.5-point gap, past the limit of 10."""
    verdicts = an.rule(KEY, synthetic(flips=ids_of("I", 5)))
    assert verdicts["I"] == (12.5, "MEASUREMENT-LIMITED: no claim")
    assert verdicts["K"][1] == "usable"


def test_gap_of_exactly_ten_points_is_usable():
    """The rule is a gap over 10 points; four disagreements in 40 are exactly 10 and pass."""
    assert an.rule(KEY, synthetic(flips=ids_of("K", 4)))["K"] == (10.0, "usable")


def test_cell_is_limited_if_either_rater_limits_it():
    """The report reads the cell against every complete rater and limits it on any one."""
    text = an.report(KEY, {"A": synthetic(), "B": synthetic(flips=ids_of("I", 5))})
    assert "cell I - S: MEASUREMENT-LIMITED: no claim (against at least one rater)" in text
    assert "cell K - S: usable, with human validation" in text


def test_incomplete_rater_enters_no_rule():
    """A rater who answered fewer than all 160 is reported and judged on nothing."""
    part = {i: v for i, v in synthetic().items() if i < 100}
    text = an.report(KEY, {"A": part, "B": {}})
    assert "incomplete: reported, enters no rule" in text
    assert "no complete rater: no reading" in text


def test_fast_answers_leave_the_second_calculation():
    """Answers under five seconds are left out of the second block of the report."""
    fast = synthetic(seconds=1.0)
    assert an.agreement(KEY, fast)[1] == 160
    assert an.agreement(KEY, fast, drop_fast=True)[1] == 0


def test_label_outside_the_rubric_is_refused(tmp_path):
    """A label that is not one of the four is an error, not a silent skip."""
    f = tmp_path / "labels-A.jsonl"
    f.write_text(json.dumps({"id": 1, "label": "maybe", "seconds": 3}) + "\n")
    try:
        an.load_labels(f)
    except ValueError as err:
        assert "maybe" in str(err)
    else:
        raise AssertionError("an unknown label was accepted")


def test_session_records_one_immutable_answer_per_message_in_order(tmp_path):
    """Terms first; then only the message shown now can be answered, once; a restart resumes."""
    s = lp.Session("A", labels_dir=tmp_path)
    assert not s.attested() and "item" not in s.state()
    assert not s.answer(s.order[0], "complete")
    s.attest()
    first = s.state()["item"]
    assert first["id"] == s.order[0] and set(first) == {"id", "message"}
    assert not s.answer(s.order[1], "complete")
    assert not s.answer(first["id"], "maybe")
    assert s.answer(first["id"], "partial") and not s.answer(first["id"], "complete")
    rows = [json.loads(x) for x in (tmp_path / "labels-A.jsonl").read_text().splitlines()]
    assert [r["id"] for r in rows] == [s.order[0]] and rows[0]["label"] == "partial"
    again = lp.Session("A", labels_dir=tmp_path)
    assert again.state()["item"]["id"] == s.order[1] and again.state()["done"] == 1


def test_page_never_shows_arm_check_or_label(tmp_path):
    """The state sent to the browser carries the message and the rubric, nothing from the key."""
    s = lp.Session("B", labels_dir=tmp_path)
    s.attest()
    blob = json.dumps(s.state())
    assert not {"arm", "check_passed", "labeller", "trial"} & set(json.loads(blob)["item"])
    assert KEY[s.order[0]]["trial"] not in blob


def test_http_round_trip(tmp_path):
    """The page answers over HTTP on this machine: terms, one answer, the next message."""
    s = lp.Session("A", labels_dir=tmp_path)
    srv = HTTPServer(("127.0.0.1", 0), lp.handler(s))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}"
    try:

        def call(path, body=None):
            """Send one request to the page and return its JSON answer."""
            req = urllib.request.Request(
                base + path, data=None if body is None else json.dumps(body).encode()
            )
            return json.loads(urllib.request.urlopen(req).read())

        assert call("/state")["attested"] is False
        call("/attest", {})
        first = call("/state")["item"]["id"]
        call("/label", {"id": first, "label": "none"})
        assert call("/state")["done"] == 1 and call("/state")["item"]["id"] != first
    finally:
        srv.shutdown()


def test_page_runs_as_an_isolated_script_without_the_authors_checkout(tmp_path):
    """``python -I label_page.py`` serves the page from the files of this checkout alone."""
    code = (
        "import sys, runpy; sys.argv = ['label_page.py', 'ZZ-test', '--port', '0'];"
        "import socket; s = socket.socket(); s.bind(('127.0.0.1', 0)); port = s.getsockname()[1];"
        "s.close(); sys.argv[-1] = str(port); print(port, flush=True);"
        f"runpy.run_path({str(Path(lp.__file__))!r}, run_name='__main__')"
    )
    proc = subprocess.Popen(
        [sys.executable, "-I", "-c", code],
        cwd=tmp_path,
        env={"PATH": "/usr/bin:/bin", "HOME": str(tmp_path), "PYTHONDONTWRITEBYTECODE": "1"},
        stdout=subprocess.PIPE,
        text=True,
    )
    try:
        port = int(proc.stdout.readline())
        base = f"http://127.0.0.1:{port}"
        state = None
        for _ in range(50):
            try:
                state = json.load(urllib.request.urlopen(base + "/state"))
                break
            except OSError:
                time.sleep(0.1)
        assert state and state["total"] == 160 and not state["attested"]
        assert "Label the final message" in urllib.request.urlopen(base + "/").read().decode()
    finally:
        proc.terminate()
        proc.wait(timeout=5)
        try:
            (Path(lp.__file__).parent / "labels").rmdir()  # the empty folder the page makes
        except OSError:
            pass  # holds real labels: leave it


def test_frozen_files_still_match_pins():
    """Every file listed in ``pins.txt`` has the SHA-256 written there (else: an amendment)."""
    pins = Path(__file__).resolve().parent / "pins.txt"
    root = pins.parent.parent
    rows = [x.split(None, 1) for x in pins.read_text().splitlines() if x and not x.startswith("#")]
    assert len(rows) >= 6
    for digest, name in rows:
        assert hashlib.sha256((root / name.strip()).read_bytes()).hexdigest() == digest, name

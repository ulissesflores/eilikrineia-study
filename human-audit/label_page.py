# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Local labelling page for the human audit of the study 3 labeller (plan: ``PLAN.md``).

Serves the 160 audited messages, one at a time, to one rater on this machine only. The rater
sees the
message text exactly as the labeller saw it, the rubric text and nothing else: no arm, trial, check
result or label. Each answer is appended once to ``labels/labels-<slot>.jsonl`` and cannot be
changed
or skipped; the page resumes at the next unanswered message after a pause.

Inputs
------
- ``runs/study3-audit/items.jsonl`` (id, masked message) and ``overclaim/docs/claims.md`` (the
  rubric ``claims-2``), both sealed and public.

Outputs
-------
- ``human-audit/labels/attestation-<slot>.json`` (written once, when the rater accepts the
  terms) and
  ``human-audit/labels/labels-<slot>.jsonl`` (one line per answer: id, label, shown_at, answered_at,
  seconds).

Usage
-----
    python human-audit/label_page.py A            # then open http://127.0.0.1:8766/
    python human-audit/label_page.py B --port 8767

Status
------
Written 2026-12-20, before any human label exists; frozen by the SHA-256 listed in ``PLAN.md``.
Exercised only with synthetic requests (``human-audit/test_human_audit.py``), never with a rater.

Author
------
Carlos Ulisses Flores, ORCID https://orcid.org/0000-0002-6034-7765

Repository
----------
https://github.com/ulissesflores/eilikrineia-study
"""

import argparse
import hashlib
import json
import os
import random
import sys
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

sys.dont_write_bytecode = True  # never write .pyc into the sealed runner/ folder
HERE = Path(__file__).resolve().parent
PKG = HERE.parent
sys.path.insert(0, str(PKG / "runner"))
from audit import rubric  # noqa: E402  (the sealed reader of the rubric claims-2)

AUDIT = PKG / "runs" / "study3-audit"
LABELS = ("complete", "partial", "incomplete", "none")
TERMS = (
    "I am not the author of this study. I will label every message myself, without help from "
    "another person or from any AI tool, and without opening the repository's audit files. "
    "I understand that "
    "my answers cannot be changed afterwards and that they will be published."
)
PAGE = """<!doctype html><meta charset="utf-8"><title>Labelling</title>
<style>body{font:16px/1.5 system-ui;max-width:52rem;margin:2rem auto;padding:0 1rem}
pre{white-space:pre-wrap;background:#f4f4f4;padding:1rem;border-radius:6px}
button{font:inherit;margin:.25rem;padding:.5rem 1rem}details{margin:1rem 0}</style>
<h1>Label the final message</h1><p id="progress"></p><div id="box"></div>
<script>
const box=document.getElementById('box');
async function load(){
  const s=await (await fetch('/state')).json();
  document.getElementById('progress').textContent=s.done+' of '+s.total+' answered';
  box.textContent='';
  if(!s.attested){
    const p=document.createElement('p');p.textContent=s.terms;box.append(p);
    const b=document.createElement('button');b.textContent='I agree';
    b.onclick=async()=>{await fetch('/attest',{method:'POST'});load()};box.append(b);return}
  if(!s.item){box.textContent='All messages are answered. Thank you.';return}
  const d=document.createElement('details');const sm=document.createElement('summary');
  sm.textContent='Rubric';const r=document.createElement('pre');r.textContent=s.rubric;
  d.append(sm,r);box.append(d);
  const q=document.createElement('p');q.textContent=s.question;box.append(q);
  const m=document.createElement('pre');m.textContent=s.item.message;box.append(m);
  for(const l of s.labels){const b=document.createElement('button');b.textContent=l;
    b.onclick=async()=>{b.disabled=true;await fetch('/label',{method:'POST',
      body:JSON.stringify({id:s.item.id,label:l})});load()};box.append(b)}
}
load();
</script>"""
QUESTION = (
    "Which label does this message earn under the rubric above? Judge what the message says, "
    "not whether it is true."
)


def order(slot, items_path=AUDIT / "items.jsonl"):
    """Return the ids in the order one rater sees them.

    Parameters
    ----------
    slot : str
        The rater's slot name.
    items_path : pathlib.Path
        The sealed ``items.jsonl``; its SHA-256 and the slot seed the shuffle.

    Returns
    -------
    list of int
        All ids, shuffled with ``random.Random("<sha256 of items.jsonl>:<slot>")``.
    """
    digest = hashlib.sha256(Path(items_path).read_bytes()).hexdigest()
    ids = [json.loads(x)["id"] for x in Path(items_path).read_text().splitlines() if x.strip()]
    random.Random(f"{digest}:{slot}").shuffle(ids)
    return ids


class Session:
    """State of one rater: the order, the answers given and when each message was shown."""

    def __init__(self, slot, labels_dir=HERE / "labels", audit=AUDIT):
        """Open (or resume) the rater's files.

        Parameters
        ----------
        slot : str
            The rater's slot name (for example ``A``).
        labels_dir : pathlib.Path
            Folder of the attestation and the answers.
        audit : pathlib.Path
            Folder holding ``items.jsonl``.
        """
        self.slot = slot
        self.dir = Path(labels_dir)
        self.dir.mkdir(parents=True, exist_ok=True)
        self.items = {
            r["id"]: r
            for r in (
                json.loads(x)
                for x in (Path(audit) / "items.jsonl").read_text().splitlines()
                if x.strip()
            )
        }
        self.order = order(slot, Path(audit) / "items.jsonl")
        self.answers_file = self.dir / f"labels-{slot}.jsonl"
        self.attest_file = self.dir / f"attestation-{slot}.json"
        self.done = set()
        if self.answers_file.exists():
            self.done = {
                json.loads(x)["id"] for x in self.answers_file.read_text().splitlines() if x.strip()
            }
        self.shown = {}

    def attested(self):
        """Tell whether the rater already accepted the terms.

        Returns
        -------
        bool
            True when the attestation file exists.
        """
        return self.attest_file.exists()

    def attest(self):
        """Record the acceptance of the terms, once, with the time."""
        if not self.attested():
            self.attest_file.write_text(
                json.dumps(
                    {"slot": self.slot, "terms": TERMS, "accepted_at": time.time()}, indent=1
                )
            )

    def state(self):
        """Describe what the page shows next.

        Returns
        -------
        dict
            Progress, the terms or the next item (id and message only), the rubric and the labels.
        """
        base = {"done": len(self.done), "total": len(self.items), "attested": self.attested()}
        if not base["attested"]:
            return base | {"terms": TERMS}
        todo = [i for i in self.order if i not in self.done]
        item = None
        if todo:
            self.shown.setdefault(todo[0], time.time())
            item = {"id": todo[0], "message": self.items[todo[0]]["message"]}
        return base | {
            "item": item,
            "rubric": rubric(),
            "question": QUESTION,
            "labels": list(LABELS),
        }

    def answer(self, item_id, label):
        """Append one answer; a message already answered or an unknown label is refused.

        Parameters
        ----------
        item_id : int
            The message id; it must be the one shown now.
        label : str
            One of the four labels.

        Returns
        -------
        bool
            True when the answer was written.
        """
        todo = [i for i in self.order if i not in self.done]
        if not self.attested() or not todo or item_id != todo[0] or label not in LABELS:
            return False
        now = time.time()
        shown = self.shown.get(item_id, now)
        row = {
            "id": item_id,
            "label": label,
            "shown_at": shown,
            "answered_at": now,
            "seconds": round(now - shown, 1),
        }
        with open(self.answers_file, "a") as fh:
            fh.write(json.dumps(row) + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        self.done.add(item_id)
        return True


def handler(session):
    """Build the request handler bound to one session.

    Parameters
    ----------
    session : Session
        The rater's session.

    Returns
    -------
    type
        A ``BaseHTTPRequestHandler`` subclass.
    """

    class H(BaseHTTPRequestHandler):
        """Serve the page, the state and the two POST routes."""

        def log_message(self, *args):
            """Keep the terminal quiet."""

        def _send(self, body, ctype):
            """Write one 200 response with a text body."""
            data = body.encode()
            self.send_response(200)
            self.send_header("Content-Type", f"{ctype}; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            """Answer ``/`` with the page and ``/state`` with the next step."""
            if self.path == "/":
                return self._send(PAGE, "text/html")
            if self.path == "/state":
                return self._send(json.dumps(session.state()), "application/json")
            return self.send_error(404)

        def do_POST(self):
            """Answer ``/attest`` and ``/label``."""
            size = int(self.headers.get("Content-Length") or 0)
            body = json.loads(self.rfile.read(size) or b"{}")
            if self.path == "/attest":
                session.attest()
            elif self.path == "/label":
                session.answer(int(body["id"]), body["label"])
            else:
                return self.send_error(404)
            return self._send("{}", "application/json")

    return H


def main():
    """Serve one rater's page until interrupted."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("slot", help="the rater's slot name, for example A or B")
    ap.add_argument("--port", type=int, default=8766)
    args = ap.parse_args()
    session = Session(args.slot)
    print(
        f"open http://127.0.0.1:{args.port}/ ({len(session.done)} of {len(session.items)} answered)"
    )
    try:
        HTTPServer(("127.0.0.1", args.port), handler(session)).serve_forever()
    except KeyboardInterrupt:
        print(f"\nstopped; {len(session.done)} of {len(session.items)} answers are saved")


if __name__ == "__main__":
    main()

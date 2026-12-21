"""Turn swarm records (lab key logs) into MCP run folders, the input of
pyularn.replay and of the nightly replay publisher.

    USER=agent python3 swarm/tools/export_runs.py OUT_DIR [NAME ...]

NAME is a record in swarm/records (speed-5, score-2, ...); none means every
record.  Each record is played again through the MCP server's own tool
handlers with recording on, so OUT_DIR/<run id>/ holds the same meta.json,
events.jsonl and summary.md a live game would leave.  The run's strategy is
the record's name, and its first action carries the record's "how" lines
as the agent's thought.
"""

import gzip
import json
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RECORDS = os.path.join(ROOT, "swarm", "records")
sys.path.insert(0, ROOT)


def export(name, out):
    from pyularn import mcp_server as ms
    from pyularn.recorder import compact_state

    with open(os.path.join(RECORDS, name + ".json"), encoding="utf-8") as f:
        record = json.load(f)
    with gzip.open(os.path.join(RECORDS, name + ".log.jsonl.gz"), "rt", encoding="utf-8") as f:
        lines = [json.loads(l) for l in f if l.strip()]
    head, entries = lines[0], [e for e in lines[1:] if "s" in e]
    home = tempfile.mkdtemp(prefix="pyularn-export-")
    os.environ["PYULARN_HOME"] = home     # no scoreboard: the difficulty asked for
    os.environ["USER"] = "Agent"
    ms.SESSION.record_dir = out
    ms.tool_new_game(dict(head["new_game"]))
    rec = ms.SESSION.recorder
    how = "%s record: %s turns, score %s.\n%s" % (
        name, record.get("turns"), record.get("score"), "\n".join(record.get("how") or ()))
    for i, e in enumerate(entries):
        args = dict(e["args"])
        if i == 0:
            args["thought"] = how
        ms.TOOLS_BY_NAME[e["tool"]]["handler"](args)
        got = compact_state(ms.SESSION.state())
        if got != e["s"]:
            raise SystemExit("%s: mismatch at action %d: logged %s, got %s" % (name, i + 1, e["s"], got))
    if not rec.closed:
        raise SystemExit("%s: the game did not end" % name)
    meta_path = os.path.join(rec.dir, "meta.json")
    with open(meta_path, encoding="utf-8") as f:
        meta = json.load(f)
    meta["strategy"] = "swarm record " + name
    meta["notes"] = dict(meta.get("notes") or {}, synopsis=how.replace("\n", " ")[:600])
    with open(meta_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(meta, f, indent=1)
        f.write("\n")
    ms.SESSION.stop()
    return rec.run_id


def main(argv):
    if not argv:
        raise SystemExit(__doc__)
    out = os.path.abspath(argv[0])
    os.makedirs(out, exist_ok=True)
    names = argv[1:] or sorted(f[:-len(".json")] for f in os.listdir(RECORDS)
                               if f.endswith(".json"))
    for name in names:
        print(name, export(name, out), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])

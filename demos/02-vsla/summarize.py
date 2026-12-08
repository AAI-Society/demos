"""Print the verifier's headline and one line per check.

vsla_verify.py prints a headline followed by a JSON report. This reads that
output on stdin and prints the same facts as a table. It adds nothing.
"""
import json
import sys

text = sys.stdin.read()
start = text.index("{")
headline = text[:start].strip()
report = json.loads(text[start:])

print(headline)
for pillar, body in report["pillars"].items():
    for check in body["checks"]:
        mark = "ok " if check["ok"] else "no "
        print(f"  {pillar:<11} {check['id']:<3} L{check['level']} {mark} {check['detail'][:86]}")

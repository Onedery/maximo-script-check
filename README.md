# Script Check for IBM Maximo automation scripts

A free checker that reads Maximo automation scripts and flags the patterns worth a second look before they go live.

Teams moving to Maximo Application Suite (MAS) are converting Java customizations into automation scripts, often with AI. Script Check runs on your own machine. It never runs your scripts and never sends them anywhere.

## Run it

You need Python 3.9 or later. There is nothing to install: it is one file with no dependencies.

```bash
python lbcheck.py path/to/scripts/          # check every script in a folder
python lbcheck.py my_script.py --format json
python lbcheck.py scripts/ --fail-on medium # exit code 1 on medium or high findings
python lbcheck.py --list-rules
```

For GitHub code scanning, write SARIF and never fail the step so the upload still runs:

```bash
python lbcheck.py scripts/ --format sarif --fail-on never > lbcheck.sarif
```

Try it on the samples: `python lbcheck.py examples/risky_script.py`

## What it checks

| Rule | Severity | What it flags |
| --- | --- | --- |
| LB001 | High | MboSet opened through MXServer and never closed |
| LB002 | Medium | MboSet opened through MXServer inside a loop |
| LB003 | High | Where clause built by joining strings with values |
| LB004 | Medium (advisory) | Hardcoded site, organization, user name or URL |
| LB005 | Medium, or low with an explaining comment | setValue flags that skip access checks, validation or actions |
| LB006 | High | Password, API key or token written into the script |
| LB007 | High | Sensitive value written to a log |
| LB008 | Low | Script has no logging |
| LB009 | Low | Explicit save() call |
| LB010 | High | Database connection never released |
| LB011 | Low | count() called more than once on the same set |
| LB012 | Low | Costly call inside a log statement with no logging check |
| LB013 | High or medium (opt-in) | An input an AI agent supplies (script run as a MAS 9.2 MCP tool) used with no check first |

LB013 runs only when you name the tool inputs: add `# lbcheck: tool-inputs assetnum,newstatus` to the script or pass `--tool-inputs assetnum,newstatus`. Its source is IBM Ideas MASM-I-1931 and MASM-I-1932, not IBM Documentation.

Both languages Maximo runs by default are covered: Jython (`.py`, `.jy`, `.jython`) and JavaScript (`.js`).

Findings are patterns to review, not proof of a defect. A clean result is not a guarantee.

IBM Maximo Manage also has a built-in Script Warning feature for scripts already saved in Maximo. Script Check runs earlier, on the script files, before they get there.

## Main sources

- IBM Support, "Scripting Best Practices for Performance" (PDF): MXServer sets are outside the transaction and the script must close them (LB001, LB002).
- IBM Maximo automation script documentation, "Scripting best practices": repeated count() calls and logging checks (LB011, LB012); MBO constants (LB005).
- IBM Documentation, object structure query example using SqlFormat (LB003).
- MITRE CWE-798 and CWE-532, OWASP logging guidance (LB006, LB007).

## Want a second pair of eyes?

- Free MAS migration script checklist: https://www.loadbearingeam.com/free-checklist
- Free written review of one converted script, within 48 hours: https://www.loadbearingeam.com/script-review

## License

Apache License 2.0. See LICENSE and NOTICE. The Load Bearing name and logo are not covered by the license.

Load Bearing is independent and not affiliated with IBM. Maximo is a trademark of IBM.

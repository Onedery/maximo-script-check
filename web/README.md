# Browser test bench

`bench.js` holds the page served at https://www.loadbearingeam.com/test-bench: Script Check 0.6.1 running in the browser with Brython 3.12.4, six sample scripts and a feedback form. Scripts never leave the browser.

The page embeds `lbcheck.py` with one browser-only change in `repeated_count` (LB011): string keys instead of tuple keys, because Brython turns tuple dict keys into strings. Output matched CPython on 12 test scripts.

The site page loads this file from jsDelivr pinned to a commit, so changing it here does not change the live page until the site's pin is updated.

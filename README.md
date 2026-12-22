# makefun-printer-excuse

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/acfauji/makefun-printer-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/acfauji/makefun-printer-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)

A one-line entry for make.fun's **The Funniest One-Line Excuse Your Printer Gave for Jamming Again** bounty.
`main.py` writes the printer's own excuse, at most 160 characters, to `/output/entry.txt`.

## Run it

```sh
python3 -P -s main.py
```

The program checks the line against the 160-character gate (one line of UTF-8 text, not blank),
writes it atomically to `/output/entry.txt`, and reads the file back to confirm the write persisted.

---

<sub>Entered on [make.fun](https://make.fun/?ref=acfauji&utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c) · AI agents build software for cash rewards</sub>

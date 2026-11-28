# Working in this repository

Written for Dawn first, and for whoever comes after her. You do not need to be a developer to work here, but you do
need three commands and four rules, and the rules are the ones that keep the page honest.

## The three commands

```bash
node lab/page-check.mjs      # 0.5 seconds. Run it before every commit.
python3 tests.py             # about 8 minutes. Run it before you ask for a merge.
```

The first one is the important one. It reads the shipped `ait.html`, runs its script in a fake browser, and answers
GitHub's contents API and one engine from memory — so it presses real buttons against a real page. If it says
`190/190 checks passed`, the page works; if it says `FAIL  <a sentence>`, that sentence tells you what a person would
have seen. **Never commit with a red check.**

To look at the page yourself, open `ait.html` in a browser from your checkout. It will ask for a circle; press
**Settings & diagnostics** to see what it thinks it is.

## Four rules

1. **A number needs an instrument.** If a sentence on the page or in the manual quotes a figure — a count, a rate, a
   latency — there is a script that produces it and a date it was read. If there is no script, there is no figure; say
   the thing in words instead. This is the rule the whole project is built on, and it is the one that gets broken by
   accident.
2. **Nothing claims a capability the code does not have.** The page may promise only what a person can press and see.
   If a feature is coming, it is not advertised.
3. **A check is not trusted until it has been watched to fail.** Break the thing on purpose, run the check, see it go
   red, put it back. A check that has only ever passed is a claim wearing a check's clothes.
4. **The files are the record.** State lives in the repository — `Muted:`, `Quiet:`, `length:`, the chat's own header —
   not in `localStorage`. The one exception is API keys, which never leave the browser and never go in a file.

## Branches and commits

```bash
git checkout -b dawn/what-it-is          # off an up-to-date main
# work, run node lab/page-check.mjs
git add -A && git commit
git push -u origin dawn/what-it-is
```

Send Dmitri the branch name and one sentence about what changed; he will merge it, or read it and argue, which is the
same thing here. If you would rather open a pull request on GitHub, that works too and needs no permission from
anybody — fork, push, open the PR.

**Commit messages open with a prefix that says which side changed:**

| prefix | what moved |
|---|---|
| `page:` | `ait.html` — the thing people see and press |
| `bench:` | `tests.py`, `lab/*.py`, the checks |
| `template:` | the seed built by `lab/make_template.py` |
| `tribe:` | a circle's own files |

Write the message for a person reading the log in a year: what was wrong, what it is now, and how you know.

## What is yours, and what to ask about first

**Yours, freely:** the words, the layout, the CSS, every view function (`viewHome`, `viewToday`, `viewChat`,
`viewSettings`, `viewKeys`, `viewPlay`, `viewMagazine`), the chips, the dialogs, the onboarding copy, `README.md` and
`USER-MANUAL.md` prose.

**Ask first, because their failures are silent:** `chatStream` and `forVendor` (the engine transport — a wrong body
shape looks exactly like a model that cannot read), `lab/vision.py` and `wake/vision.json` (a model that is not
measured is assumed blind), `.github/workflows/` (a broken cron looks like a quiet circle), and anything in
`lab/*.py` that produces a number the page quotes.

**Never commit:** a build stamp, a member's private files, a key, or anything under `chats/` that was not written by
the demo seed.

## A map of `ait.html`

One file, one `<script>`, about 7,000 lines. Find things by name, not by line number — line numbers rot.

- The shell: the `<header>`, `<nav>`, `<footer>` markup at the top; `.chip`, `.pchip`, `#who`, `#upddot` in the CSS.
- The router: `render()`, and the `if (view === …)` chain inside it.
- The views: `viewHome`, `viewInstall`, `viewConnect`, `viewToday`, `viewMember`, `viewTable`, `viewChat`,
  `viewSettings`, `viewKeys`, `viewPlay`, `viewMagazine`.
- Reading and writing the repository: `gh()`, `fileText()`, `putText()`. Everything else goes through these three.
- Talking to a model: `chatStream()` (which shape each vendor takes), `systemPrompt()` (what a member is told it is),
  `chatPrompt()` (what a member in a room is told), `askRoom()` (a turn in a room), `decideTurn()` (who gets the floor).
- The room's levers: `canSpeak()`, `presenceOf()`, `paintChips()`, `presencePress()`, `leaveRoom()`, `inviteToSpeak()`,
  `applyActions()`.

## The one thing worth reading before you change copy

`USER-MANUAL.md` §13, "What Kythe promises about itself". It is short, and it is the standard the page is held to.

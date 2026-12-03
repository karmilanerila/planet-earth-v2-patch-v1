# REPORT — Planet Earth v2.0 Patch Notes V1

Slug: `u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c` ($2 top 3, FREE)
Repo: `karmilanerila/planet-earth-v2-patch-v1` — entrypoint `main.py`
Gate 0 (live, 3 Des 21:5x WIB): status open, acceptingSubmissions True,
FREE, paidPlaces 3, 79 subs. Theoretical floor trivial (1–180 char line) — PASS.

## Final entry (139 chars, 1 line, gate OK)

> v2.0.1 — Fixed: daylight saving now ends exactly once. 1.2M clocks set
> themselves back twice. Fix: clocks now ask permission. They said no.

Family: fix that shipped and backfired. Gate pola pemenang 3/3: (a) objek
spesifik — daylight saving + 1.2M clocks; (b) adegan konkret — clocks set
themselves back twice; (c) mekanisme mengejutkan — the fix asks permission
and the clocks refuse. V1 = angle terkuat.

## 20 candidates (all 1–180 chars, single line, verified by script)

| # | Line (short) | Chars | Gate a/b/c |
|---|---|---|---|
| C1 | gravity now applies on Mondays too | 152 | 3/3 |
| C2 | tide schedule fixed, Moon filed complaint | 175 | 3/3 |
| C3 | drizzle falling upward, umbrellas too | 123 | 3/3 |
| C4 | Sun sets at 18:42, "too on time" | 162 | 3/3 |
| C5 | Pacific leak, 2mm, puddle in Nevada | 157 | 3/3 |
| C6 | birds migrate in alphabetical order | 149 | 3/3 |
| C7 | Wi-Fi drops when a butterfly lands | 132 | 2/3 (cliché trope) |
| C8 | clouds render at 4K, fog now premium | 132 | 3/3 |
| C9 | Moon phases in reverse, werewolves Tuesdays | 127 | 3/3 |
| C10 | Earth tilts 23.4°, tilt is load-bearing | 97 | 2/3 (no scene) |
| C11 | Mondays still occur weekly | 106 | 1/3 (cliché) — CUT |
| C12 | Pacific still salty | 99 | 1/3 — CUT |
| C13 | time zones disagree, noon a local rumor | 104 | 2/3 (weak mechanism) |
| C14 | gravity pulls down, "Up unimplemented" | 108 | 2/3 |
| C15 | **DST ends once, clocks said no — WINNER** | **139** | **3/3** |
| C16 | ozone hole moved to Tuesdays | 139 | 3/3 |
| C17 | earthquake notice upgraded to a shrug | 124 | 2/3 |
| C18 | snow files a complaint form | 143 | 3/3 |
| C19 | Moon orbit tightened 3cm | 129 | 3/3 |
| C20 | volcanoes on schedule, Pompeii missed memo | 145 | 3/3 |

Strict Judge top 5: C15, C5, C20, C2, C6.

## Internal pairwise (round-robin, blind, dry-editor rubric)

- C15 vs C5: C15 wins — "They said no" is the sharper deadpan closer; 4 beats vs 3.
- C15 vs C20: C15 wins — personified refusal beats "It is still warm" on surprise.
- C15 vs C2: C15 wins — tighter; "They said no" > "Moon filed a complaint".
- C15 vs C6: C15 wins — more beats and concrete numbers.
- C5 vs C20: C5 wins — beaches relocate + Nevada puddle out-escalates one witness.
- C5 vs C2: C5 wins — 2mm/Nevada more absurdly precise than tide waiting.
- C5 vs C6: C5 wins — more numbers, more escalation.
- C20 vs C2: C20 wins — Pompeii witness beats Moon complaint.
- C20 vs C6: C20 wins — "still warm" beat + witness beats alphabet gag.
- C2 vs C6: C6 wins — alphabetical migration is the tighter mechanism.

Tally: C15 4–0, C5 3–1, C20 2–2, C6 1–3, C2 0–4. Absolute winner: **C15**.

## Pairwise vs CLOSED release-notes winners (live final board, fetched 3 Des 21:5x WIB)

Source: `GET /api/competitions/u-mgwals-release-notes-from-real-life-d5b2f040/leaderboard?phase=final`
— #1 illyash22 755956 is a label ("Hotfix: you too regression"), text not
visible, so it cannot be a text opponent (winner-patterns §0: label = noise).
Opponents used (full text visible): #2, #3, #6.

- **C15 vs #2 Dishes v1.0.5 (lufiaq, 750090): LOSE** — Dishes' escalation
  chain (smell → film → tenant → second pan → WONTFIX) out-densities C15;
  four vivid beats beat C15's punchline-driven arc.
- **C15 vs #3 smoke detector BUG-0317 (anzzz, 733597): WIN (narrow)** — same
  backfire structure, but C15's personified refusal ("They said no") is a
  more surprising mechanism than removing a battery, and its closer lands
  harder than "known issue".
- **C15 vs #6 six glasses / night water (azmiarif-faris, 671798): WIN (clear)**
  — six glasses is a single reframe with no numbers, no scene, no second
  beat; C15 has version, exact numbers, a fix, and a deadpan punchline.

**Verdict: 2/3 wins → GATE LOLOS. C15 is submitted as V1.**

## Local verification

- `MAKEFUN_OUTPUT_DIR=/tmp/pe-out python3 main.py` → wrote entry.txt (139 chars)
- entry.txt: 141 bytes, 139 chars, 1 line, mode 0644, gate 1–180 OK, no trailing newline.
- `main.py` parses OK; stdlib only; no tempfile/mkstemp; no /output deletion.
- main.py written fresh in this session, revised in 2 separate edit turns
  (added validate() gate check; added no-trailing-newline write + stdout report).

## Repo hygiene (verified live)

- Files: main.py, README.md (3 live badges + ?ref=h379tqrk), LICENSE (MIT + SPDX),
  prompt.txt, REPORT.md. No kit/, no comp.json, no req.json, no freshness.json.
- GitHub repo created 22:32 WIB 3 Des (after a ~25-min secondary rate-limit
  wait; first two create attempts refused "too many repositories, too quickly").
- Push: `main -> main`, commit 6baca8698ff75096fcec6ae4516ad196ee8fbe19
  (HEAD, verified via `git rev-parse` after push).
- About (verified via `gh repo view --json homepageUrl,repositoryTopics,name`):
  homepage https://make.fun/c/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c,
  topics ["makefun"].

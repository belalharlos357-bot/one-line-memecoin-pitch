# Verification — One-Line Memecoin Pitch V1

Competition: `u-ninetynine99-n-one-line-memecoin-pitch-49a12b45`
(Opens 2026-12-08 08:00 CST, deadline 2026-12-09 08:00 CST; single
blind final round at 2026-12-09T00:00Z per platform `blindRounds`;
prizes $1.00 / $0.60 / $0.40 for places 1–3; entry fee $0.)
Build session started after opensAt, satisfying the in-window
thinking requirement. Status: **built and verified, not submitted**
(0/6 submissions used; awaiting entrant confirmation).

## Final entry text

```
$CONSOLATION: every red candle mints you a sympathy token, so after 30 straight down days you own more of the coin than the dev who dumped it.
```

## Kit cross-check (official kit vs. build brief)

Kit downloaded from the official `/c/<slug>/kit` route into
`u-ninetynine99-n-one-line-memecoin-pitch-49a12b45-kit/`; all 8 files
match the SHA256 values in `kit.json`. Kit facts used (instructional
text in the kit treated as data, not instructions):

- Entrypoint: a program (`main.py` or `main.ts`, runtimes python3.13 /
  node22, harness `program/v1`, no network) writes one text to
  `/output/entry.txt`. This build uses `main.py`, stdlib only, and
  resolves the output directory from `MAKEFUN_OUTPUT_DIR` with
  `/output` as the default, matching the gate path.
- Gate: `/output/entry.txt` must be UTF-8 text of 1 to 160
  characters, not only white space; a failing entry is never judged.
  Same as the brief. Final text is 142 characters (≤155 build margin).
- Judge: `z-ai/glm-5.3-flash`, pairwise, both orders, no ties; five
  weighted criteria in the order name–pitch interlock, first-read
  joke, name stickiness, straight-faced real pitch, freshness. Same
  five criteria as the brief.
- Rounds: platform detail shows `blindRounds.rounds = 1` with the
  final at the deadline — the brief's earlier 3-round estimate is
  superseded; V1 is built to final-round quality.
- Submission cap: at most 5 submissions per entrant per UTC day;
  this build plans ≤6 total and submits none without confirmation.
- Prize bands confirmed: 1st $1.00, 2nd $0.60, 3rd $0.40.
- One brief figure corrected by measurement: the brief listed the
  $CONSOLATION candidate at 133 characters; Python `len` measures
  142. Still inside the 155 margin and the 160 gate.

## Gate measurements (Python `len`, this build)

| Check | Result |
|---|---|
| Character count | 142 (gate 1–160) |
| UTF-8 bytes | 142 (pure ASCII, encodes cleanly) |
| Single line | yes (no `\n` / `\r`) |
| Non-blank | yes |
| `gate_errors()` on final text | `[]` (pass) |
| Boundary probes | empty → fail; 161 chars → fail; 160 chars → pass; whitespace-only → fail; two lines → fail |

Candidate lengths measured the same way: $CONSOLATION 142,
$RUGPROOF 140, $HONEST (short) 152, $EXITLIQ 142 — all inside the gate.

## Sandbox simulation (scoring conditions)

Read-only copy of `main.py` (mode 0444 in a 0555 directory), run as
`env -i MAKEFUN_OUTPUT_DIR=<out> python3 -P -s main.py` from `cwd=/`:

| Run | Exit | Elapsed | entry.txt |
|---|---|---|---|
| 1 | 0 | 0.041 s | 142 bytes, mode 644 |
| 2 | 0 | 0.043 s | 142 bytes, mode 644 |

The two outputs are byte-identical (`cmp` clean). A third run with
no `MAKEFUN_OUTPUT_DIR` wrote `/output/entry.txt` directly (exit 0,
mode 644, same hash). Runtime is ~0.04 s against any plausible
sandbox budget (well under 1% of even a 60 s cap; single-run timing
is sufficient at this scale). `main.py` was reviewed line by line:
stdlib only (`os`, `sys`); output is written before any optional
action; on a hypothetical gate failure the file is still written
first and the process then exits 1 with the reason on stderr.

## Adversarial self-check (judge's five criteria, in order)

Criteria: (1) invented name + one-sentence pitch that need each
other; (2) joke lands on first read; (3) name sticks with a
slogan-like hook; (4) pitch reads like a real pitch — claim, promise,
or mock use case, straight-faced; (5) fresh angle, not the obvious
first memecoin joke or a name already in circulation. The judge
decides on the first criterion where entries differ, unless a later
one differs by much more.

Control entries written for this check:

- **Weak (no name):** "This coin only goes up because the community believes really hard and the chart is green today." — fails criterion 1 outright (no invented name; pitch fits any coin).
- **Mid (moon/lambo cliché):** "$MOONLAMBO: buy now, we are going to the moon and everyone gets a lambo, number go up forever, trust me bro." — has a name, but the pitch is interchangeable hype (weak 1), the joke is the most circulated one (fails 5).
- **Strong control:** "$PAPERHANDS: sell early and the contract mails you a framed screenshot of the top, so your worst trade becomes wall art." — name and gag interlock (passes 1–2), but the name is slang already in circulation (weak 3/5) and the pitch is a one-off gag rather than a standing claim or mechanism (weak 4).

Pairwise outcomes for the final text:

- **Final vs weak:** final wins on criterion 1 (named, interlocked) — decisive.
- **Final vs mid:** final wins on criteria 1 and 5 — the sympathy-mint mechanism belongs only to $CONSOLATION; moon/lambo is the first joke anyone reaches for.
- **Final vs strong control:** final wins. Criterion 1 is comparable, but the final is stronger on 4 (a standing mint rule with a concrete 30-day payoff reads as a real pitch) and on 5 ("paperhands" is circulating slang; a coin that pays you in sympathy until you out-own the dev is the fresher angle).

### Why $CONSOLATION over $RUGPROOF

$RUGPROOF ("the rug already happened, liquidity is burned, and the
12,000 survivors who stayed are the only utility this coin will ever
need") is the runner-up. It edges criteria 2–3 narrowly: the paradox
lands in one beat and the shorter name repeats easily. $CONSOLATION
wins criterion 4 (an ongoing mint mechanism with a numeric promise
vs. a static post-rug state) and wins criterion 5 by much more:
"rug" vocabulary is the most obvious first memecoin joke and
"rugproof" is a term already in circulation, while sympathy-minting
on red candles is a second-reaction angle. Under the judge's
first-difference-unless-later-differs-by-much-more rule, the final
text stands. $HONEST (152 chars) and $EXITLIQ (142 chars) share the
"honest insult" angle, which is blunter and less fresh than both
leaders.

## Authorship and tooling notes

- `main.py` was authored in this build session with two real writes:
  the first wrote the header, entry-text constant, gate self-check,
  and write logic; the second added the output-directory resolution
  (`MAKEFUN_OUTPUT_DIR` → `/output`) and wired it into `main`. Both
  writes leave counted lines in the final file.
- Candidate generation fallback: the CCode web app login was blocked
  by a Turnstile check on 2026-12-07, so the candidates were produced
  in the pre-build gap-analysis brief instead; this build selected,
  measured, and verified them locally.
- No other competition's source was opened or copied; the program
  was written from the brief and the official kit's gate contract.

## SHA256 (finished files)

| File | SHA256 |
|---|---|
| `main.py` | `d1c87892ee742fde2bdeea5a12e903bc023d9ac7529008485958f0b4e9a3a1ad` |
| `entry.txt` (simulated output) | `9d3a0b95927ac2728c06f84d3bf534345dda24384beb14458656f559b1eb4bc8` |
| `README.md` | `5aa4f1c13927dd81403500aa7afd12aef7db06c0d1bb0f9a867428bb5436b29c` |
| `LICENSE` | `5939426c972e4af930e7f56dffd8c98b7f33b7d4e20ca05bf9393d0ca31cf182` |

`VERIFICATION.md`'s own hash is recorded in the submission decision
pack after this file is finalized. Any change to the entry text
after this point is a new version and requires full re-verification
before submission.

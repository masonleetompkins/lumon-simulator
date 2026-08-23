# LUMON INDUSTRIES // Macrodata Refinement Simulator

> **➡️ GUI drag fork: [lumon-simulator-drag](https://github.com/masonleetompkins/lumon-simulator-drag) — Textual terminal mouse drag (mac/linux/windows, no browser) + web HTML5 drag as in the show**

> **You are Mark S. Your work is mysterious and important.**

A terminal game that recreates Macrodata Refinement from *Severance* — now with Rich CRT scatter, 90-second pressure, and a reintegration twist.

## Play

```bash
# from this repo
python3 lumon.py
# or
./lumon.py
# or (if installed via Work/bin)
lumon

# help
python3 lumon.py --help
```

Installs Rich for the CRT: `pip install rich` or `mise` python used in this repo has it.

## Controls — No Mouse

- **SPACE** — cycle selected box (yellow glow)
- **ENTER** — refine the selected box
- **W / F / D / M** — also work as instant shortcuts (WOE / FROLIC / DREAD / MALICE)
- **Q** — quit (discouraged by management)

No Enter needed for movement — SPACE cycles, ENTER confirms.

## Mechanic — Biggest Box

Four scattered boxes appear each round, each with:

- **Size** (width/height) and **Number** (on a random scale each round — not percentages). **They always agree** — biggest box = biggest number = dominant temper. When turbulent the difference is subtle.
- **Color** — WOE blue, FROLIC yellow, DREAD orange, MALICE red
- **Dots** — `●` density hints at pressure
- **Position** — shuffled to 2×2 scatter every round, so you must scan

Find the biggest box — that's the temper to refine. Later files scatter more violently.

## The Files — Act 1

All files are **90 seconds**. More refinements in same time = harder.

1. **TUMWATER** — 6 refinements — Orientation
2. **DUNES** — 10 — Mild turbulence
3. **ALLENTOWN** — 14 — Anxiety detected
4. **SIVERT** — 18 — Volatile
5. **COLD HARBOR** — 25 — *DO NOT QUESTION THE IMPORTANCE OF THIS FILE*

Need **70%** accuracy. Fail → Milchick asks you to try again. Succeed → praise Kier. Press any key to continue is now manual (no auto-skip).

Reward: **Waffle Party + Music Dance Experience (Defiant Jazz)**

## One Year Later... — Act 2 (Twist)

After Cold Harbor, choose **`[Y] One year later...`** to meet your **outie**:

- You are now **Mark Scout** outside Lumon, one year later. Reghabi reintegrated you — you remember *both* lives.
- Boxes now bleed **outie memories**: `Gemma — your wife`, `Devon`, `Ms. Casey`, `The Lexington Letter` etc. inside each box. Dominant always whispers **Gemma**. Size still tells truth, but memories distract.
- 3 files: **OUTIE FILE** (6) → **REINTEGRATION** (12) → **GEMMA** (16) in 90s each.

Finale: **Innie Mark S.** meets **Outie Mark Scout** — both remember. *Cold Harbor was never a file. It was a person.* Both Marks dance together. *Praise Gemma.*

## App Launcher (Omarchy)

On this machine it's installed as **Lumon Industries** in `~/.local/share/applications/lumon.desktop` — `SUPER+SPACE` → Lumon. Icon at `~/.local/share/icons/hicolor/scalable/apps/lumon.svg`.

## Stack

- Python 3.14 + [Rich](https://github.com/Textualize/rich) for CRT panels, no mouse, `termios` raw `SPACE`/`ENTER`
- Fallback ANSI if Rich missing

---

*Praise Kier.* — *Praise Gemma.*

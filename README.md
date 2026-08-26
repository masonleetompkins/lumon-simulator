# LUMON INDUSTRIES // Macrodata Refinement Simulator

> **You are Mark S. Your work is mysterious and important.**

A terminal game that recreates Macrodata Refinement from *Severance* — Rich CRT scatter, 90-second pressure, no mouse, and a reintegration twist. Find the biggest box (size = number), refine the tempers: **WOE / FROLIC / DREAD / MALICE**.

---

## Install — Newbie Guide

No Lumon indoctrination required. Works on **macOS, Linux, and Windows**.

### Requirements

- **Python 3.10+** (3.12 / 3.14 works great) — check with:
  ```bash
  python3 --version
  # or
  python --version
  ```
  If you don't have it: https://www.python.org/downloads/ — check “Add Python to PATH” on Windows.
- **pip** (comes with Python) — check with `pip --version` or `pip3 --version`
- A terminal: **Terminal** / **iTerm2** (macOS), **Terminal** / **GNOME Terminal** (Linux), **Windows Terminal** or **PowerShell** (Windows)

### 1. Get the code

**A) With git (recommended):**
```bash
git clone https://github.com/masonleetompkins/lumon-simulator.git
cd lumon-simulator
```

**B) Without git:**
1. Go to https://github.com/masonleetompkins/lumon-simulator
2. Click **Code → Download ZIP**
3. Unzip, then open a terminal *inside* that folder (right-click → Open in Terminal on most systems)

### 2. Install the one dependency (Rich)

Rich draws the CRT panels. One command:

```bash
pip install rich
# if that says pip not found, try:
pip3 install rich
# or explicitly:
python3 -m pip install rich
# Windows alternative:
python -m pip install rich
```

**Isolated (recommended if you get permission errors):**
```bash
python3 -m venv .venv
source .venv/bin/activate          # macOS/Linux
# .venv\Scripts\activate           # Windows PowerShell
pip install rich
```

> **Mise users:** if you use `mise` on this machine, Python already has Rich — skip this step.

### 3. Run it

```bash
python3 lumon.py
# also works:
./lumon.py
# see options:
python3 lumon.py --help
```

If you get `permission denied` on `./lumon.py`:
```bash
chmod +x lumon.py
python3 lumon.py
```

You should see the **LUMON — Macrodata Refinement** header and `Refiner: Mark S.` — use **SPACE** to cycle boxes, **ENTER** to refine. That’s it.

### Troubleshooting

- **`ModuleNotFoundError: No module named 'rich'`**
  → You installed Rich for a different Python. Try `python3 -m pip install rich` (use the *same* `python3` you run with).

- **`python3: command not found`**
  → Try `python lumon.py` instead, or install Python and restart your terminal.

- **Colors look broken on Windows**
  → Use **Windows Terminal** (from Microsoft Store) — it handles ANSI correctly. Old `cmd.exe` works but is dimmer.

- **`pip` permission denied**
  → Use `pip install --user rich` or the venv method above.

- **Still stuck?**
  → Open an issue with your OS + `python3 --version` output.

---

## Play

```bash
# from this repo
python3 lumon.py
# or
./lumon.py
# or (if installed via Work/bin on Omarchy)
lumon

# help
python3 lumon.py --help
```

## Controls — No Mouse

- **SPACE** — cycle selected box (yellow glow)
- **ENTER** — refine the selected box
- **W / F / D / M** — also work as instant shortcuts (WOE / FROLIC / DREAD / MALICE)
- **Q** — quit (discouraged by management)

No mouse needed — SPACE cycles, ENTER confirms.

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

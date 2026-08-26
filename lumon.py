#!/usr/bin/env python3
"""
LUMON INDUSTRIES // MACRODATA REFINEMENT SIMULATOR — Rich Edition
You are Mark S. Welcome to Severance.
Keyboard only: W/F/D/M (no mouse, no click).
"""
import os
import sys
import time
import random

# --- Rich detection (fallback to ANSI if missing) ---
try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.columns import Columns
    from rich.align import Align
    from rich.text import Text
    from rich.rule import Rule
    from rich.box import ROUNDED, HEAVY, DOUBLE
    RICH_AVAILABLE = True
    console = Console()
except ImportError:
    RICH_AVAILABLE = False
    console = None

# --- Palette (ANSI + Rich) ---
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
ITALIC = "\033[3m"
GREEN = "\033[38;5;43m"
TEAL = "\033[38;5;37m"
CYAN = "\033[38;5;51m"
WHITE = "\033[38;5;15m"
GRAY = "\033[38;5;244m"
YELLOW = "\033[38;5;220m"
RED = "\033[38;5;196m"
LUMON_BG = "\033[48;5;23m"
WO_COLOR = "\033[38;5;27m"
FC_COLOR = "\033[38;5;190m"
DR_COLOR = "\033[38;5;208m"
MA_COLOR = "\033[38;5;160m"

# Rich styles (hex, Lumon teal)
LUMON_TEAL = "#4ECDC4"
LUMON_DARK = "#0a2e2e"
LUMON_CYAN = "#7FFFD4"
WO_STYLE = "bold #3b82f6"
FC_STYLE = "bold #eab308"
DR_STYLE = "bold #f97316"
MA_STYLE = "bold #ef4444"
DIM_STYLE = "dim white"
RICH_TEMPER_STYLES = [WO_STYLE, FC_STYLE, DR_STYLE, MA_STYLE]
RICH_TEMPER_NAMES = ["WOE", "FROLIC", "DREAD", "MALICE"]
RICH_TEMPER_KEYS = ["w", "f", "d", "m"]

TEMPER_NAMES = ["WOE", "FROLIC", "DREAD", "MALICE"]
TEMPER_KEYS = ["w", "f", "d", "m"]
TEMPER_COLORS = [WO_COLOR, FC_COLOR, DR_COLOR, MA_COLOR]

KIER_QUOTES = [
    "History will be kinder to me than you have been.",
    "A society founded upon the tempered excess of its members is a house built upon sand.",
    "Let us take from history only that which is good, and breathe life into it again.",
    "Vision without control is hallucination.",
    "The surest way to tame a prisoner is to let him believe he is free.",
]

FILES = [
    {"name": "TUMWATER", "desc": "A routine refresher. Find the biggest box + biggest number.", "count": 6, "time": 90},
    {"name": "DUNES", "desc": "Boxes drift. Numbers lie. Speed matters.", "count": 10, "time": 90},
    {"name": "ALLENTOWN", "desc": "Anxiety detected. Boxes scatter. 90 seconds.", "count": 14, "time": 90},
    {"name": "SIVERT", "desc": "Named for Kier's brother. Volatile. Stay fast.", "count": 18, "time": 90},
    {"name": "COLD HARBOR", "desc": "DO NOT QUESTION THE IMPORTANCE OF THIS FILE. 25 refinements, 90 seconds. COMPLETION IS MANDATORY.", "count": 25, "time": 90},
]

ACT2_FILES = [
    {"name": "OUTIE FILE", "desc": "One year later. You are Mark Scout, outside. Do you remember?", "count": 6, "time": 90},
    {"name": "REINTEGRATION", "desc": "Reghabi cut deeper. Both lives at once. Boxes bleed memories.", "count": 12, "time": 90},
    {"name": "GEMMA", "desc": "Cold Harbor was Gemma. Ms. Casey was never dead. Choose.", "count": 16, "time": 90},
]

OUTIE_MEMORIES = [
    "Gemma — your wife",
    "Devon — your sister",
    "Ricken — her husband",
    "Eleanor — the baby",
    "Petey — the map",
    "Irving's outie — the painter",
    "Burt's retirement",
    "Helly — the elevator",
    "Ms. Casey — wellness",
    "The Lexington Letter",
    "O&D — the whisper",
    "The Board — watching",
]

ACT2_BLEED = False

def clear():
    if RICH_AVAILABLE and console:
        console.clear()
    else:
        os.system("clear" if os.name == "posix" else "cls")

def pause(sec=1.2):
    time.sleep(sec)

def getch():
    try:
        import termios, tty
        fd = sys.stdin.fileno()
        old = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch = sys.stdin.read(1)
            if ch == '\x03':
                raise KeyboardInterrupt
            return ch.lower()
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)
    except Exception:
        try:
            s = input("> ").strip().lower()
            return s[0] if s else ""
        except EOFError:
            return "q"

def print_slow(text, delay=0.015, end="\n"):
    if RICH_AVAILABLE:
        # Use console for rich-aware slow print? Keep simple
        for c in text:
            sys.stdout.write(c)
            sys.stdout.flush()
            time.sleep(delay)
        sys.stdout.write(end)
        sys.stdout.flush()
    else:
        for c in text:
            sys.stdout.write(c)
            sys.stdout.flush()
            time.sleep(delay)
        sys.stdout.write(end)
        sys.stdout.flush()

# -------- Banner / Splash (Rich) --------
def banner():
    clear()
    if RICH_AVAILABLE:
        logo = Text.from_markup(
            "[bold #4ECDC4] ╦  ╦  ╦╔╦╗╔═╗╔╗╔    ╦╔╗╔╔╦╗╦ ╦╔═╗╔╦╗╦═╗╦╔═╗╔═╗\n"
            " ║  ║  ║║║║║ ║║║║    ║║║║ ║║║ ║╚═╗ ║ ╠╦╝║║╣ ╚═╗\n"
            " ╩═╝╩═╝╩╩ ╩╚═╝╝╚╝    ╩╝╚╝═╩╝╚═╝╚═╝ ╩ ╩╚═╩╚═╝╚═╝[/]\n"
            "[dim]────────────────────────────────────────────────────[/]\n"
            "[#4ECDC4]         MACRODATA REFINEMENT // v2.48.1  [dim]Rich CRT[/]"
        )
        console.print(Align.center(logo))
        console.print(Align.center(Text("Kier, Founder.   Eagan, Forever.", style="dim")))
        console.print()
        with console.status("[dim]Establishing secure connection to Severed Floor...[/]", spinner="dots"):
            time.sleep(1.6)
        console.print(Align.center(Text("● CONNECTED  —  Severed Floor Link Stable", style="bold #4ECDC4")))
        pause(0.6)
    else:
        logo = r"""
 ╦  ╦  ╦╔╦╗╔═╗╔╗╔    ╦╔╗╔╔╦╗╦ ╦╔═╗╔╦╗╦═╗╦╔═╗╔═╗
 ║  ║  ║║║║║ ║║║║    ║║║║ ║║║ ║╚═╗ ║ ╠╦╝║║╣ ╚═╗
 ╩═╝╩═╝╩╩ ╩╚═╝╝╚╝    ╩╝╚╝═╩╝╚═╝╚═╝ ╩ ╩╚═╩╚═╝╚═╝
────────────────────────────────────────────────────
         MACRODATA REFINEMENT // v2.48.1
"""
        print(TEAL + BOLD + logo + RESET)
        print(GRAY + "              Kier, Founder.   Eagan, Forever.              " + RESET)
        print()
        print(DIM + "  Establishing secure connection to Severed Floor... " + RESET, end="", flush=True)
        for _ in range(3):
            time.sleep(0.4)
            print(TEAL + "█" + RESET, end="", flush=True)
        print(" " + GREEN + "CONNECTED" + RESET)
        pause(0.6)

def splash_screen():
    banner()
    if RICH_AVAILABLE:
        instr = Table.grid(padding=(0,1))
        instr.add_column(justify="left")
        instr.add_row(Text.from_markup("[bold white]Macrodata is now SCATTERED.[/]"))
        instr.add_row(Text.from_markup(f"Four boxes appear — [{WO_STYLE}]W WOE[/]  [{FC_STYLE}]F FROLIC[/]  [{DR_STYLE}]D DREAD[/]  [{MA_STYLE}]M MALICE[/]"))
        instr.add_row(Text(""))
        instr.add_row(Text("Each box has a SIZE and a NUMBER — they always agree now.", style="white"))
        instr.add_row(Text("Find the BIGGEST box + BIGGEST number — that's the dominant temper.", style="bold #4ECDC4"))
        instr.add_row(Text("Numbers are on a random scale each round — don't think percentages.", style="dim italic"))
        instr.add_row(Text("Boxes drift to new positions every time.", style="dim italic"))
        instr.add_row(Text(""))
        instr.add_row(Text.from_markup("[bold #4ECDC4]SPACE[/] cycle selection  •  [bold #4ECDC4]ENTER[/] confirm  •  [bold yellow]90 seconds[/] per file  •  [dim]70% to pass[/]"))
        instr.add_row(Text.from_markup("[dim]Selected box glows yellow. Later files = more in same 90s. No mouse.[/]"))
        instr.add_row(Text.from_markup("[dim][yellow]Q[/] is discouraged by management.[/]"))
        panel = Panel(
            Align.center(instr),
            title="[bold #4ECDC4]⟡ WELCOME, REFINER ⟡",
            subtitle="[dim]Your work is mysterious and important  •  Rich CRT Scatter[/]",
            border_style="#4ECDC4",
            box=ROUNDED,
            padding=(1,2),
        )
        console.print(panel)
        console.print()
        console.print(Align.center(Text.from_markup("[dim]You have been selected for permanent assignment to Macrodata Refinement.[/]")))
        console.print(Align.center(Text.from_markup("[yellow]► Press any key to begin Orientation...[/]")))
        getch()
    else:
        print(LUMON_BG + WHITE + BOLD + "  WELCOME, REFINER.  ".center(52) + RESET)
        print()
        print_slow(GRAY + "  You have been selected for permanent assignment to Macrodata Refinement." + RESET, 0.015)
        print_slow(GRAY + "  Macrodata is now SCATTERED." + RESET, 0.015)
        print()
        print(TEAL + "  ┌─ INSTRUCTIONS ─────────────────────────────────┐" + RESET)
        print(WHITE + "  │ Four boxes appear: W/F/D/M with sizes+numbers   │" + RESET)
        print(f"  │   {WO_COLOR}W {WHITE}= WOE{RESET}      {FC_COLOR}F {WHITE}= FROLIC{RESET}    {DR_COLOR}D {WHITE}= DREAD{RESET}     {MA_COLOR}M {WHITE}= MALICE{RESET}  │")
        print(WHITE + "  │ Find the BIGGEST box + BIGGEST number —          │" + RESET)
        print(WHITE + "  │ that's the dominant temper. They always agree.   │" + RESET)
        print(WHITE + "  │ Numbers on random scale each round!              │" + RESET)
        print(WHITE + "  │                                                │" + RESET)
        print(WHITE + "  │ SPACE = cycle  ENTER = select biggest box.      │" + RESET)
        print(WHITE + "  │ 90 seconds per file — speed matters.           │" + RESET)
        print(WHITE + "  │ Accuracy >70% required. No mouse.              │" + RESET)
        print(TEAL + "  └────────────────────────────────────────────────┘" + RESET)
        print()
        print(YELLOW + "  >> Press any key to begin Orientation..." + RESET)
        getch()

def generate_number(difficulty=1):
    base = random.randint(2, 99)
    spread = max(0.4, 1.2 - difficulty*0.15)
    vals = [random.random()**spread for _ in range(4)]
    dominant = random.randint(0,3)
    vals[dominant] += random.uniform(0.5, 1.0)
    total = sum(vals)
    norm = [v/total for v in vals]
    sorted_vals = sorted(norm, reverse=True)
    margin = sorted_vals[0] - sorted_vals[1]
    return base, norm, dominant, margin

def render_number_screen(num, norm, margin, idx, total, level_name, correct, wrong, remaining=None, selected=0, box_numbers=None, raw_ws=None, raw_hs=None):
    # Derive box numbers + sizes from norm — B: always agree, random scale not % 
    dom = max(range(4), key=lambda x: norm[x])
    # If precomputed (for stable cycling), reuse; else generate fresh random scale
    if box_numbers is None or raw_ws is None or raw_hs is None:
        scale = random.randint(140, 480)  # random scale each round — gamified, not percentages
        base_add = random.randint(12, 45)  # random offset each round
        box_numbers = []
        for i, n in enumerate(norm):
            v = int(n * scale) + base_add + random.randint(-7, 7)
            v = max(7, v)
            box_numbers.append(v)
        max_other_num = max(box_numbers[i] for i in range(4) if i != dom)
        if box_numbers[dom] <= max_other_num:
            box_numbers[dom] = max_other_num + random.randint(8, 22)
        for i in range(4):
            if i != dom and box_numbers[i] >= box_numbers[dom]:
                box_numbers[i] = box_numbers[dom] - random.randint(6, 14)

        raw_ws = []
        raw_hs = []
        for i, n in enumerate(norm):
            w = 16 + int(n * 18)
            h = 5 + int(n * 7)
            w += random.randint(-1, 1)
            h += random.randint(-1, 1)
            raw_ws.append(max(14, min(34, w)))
            raw_hs.append(max(4, min(11, h)))
        max_other_w = max(raw_ws[i] for i in range(4) if i != dom)
        max_other_h = max(raw_hs[i] for i in range(4) if i != dom)
        if raw_ws[dom] <= max_other_w:
            raw_ws[dom] = max_other_w + random.randint(3, 5)
            raw_ws[dom] = min(36, raw_ws[dom])
        if raw_hs[dom] <= max_other_h:
            raw_hs[dom] = max_other_h + random.randint(2, 3)
            raw_hs[dom] = min(12, raw_hs[dom])
        second_w = sorted(raw_ws, reverse=True)[1] if len(raw_ws)>1 else max_other_w
        if raw_ws[dom] - second_w < 2:
            raw_ws[dom] = second_w + 2
    else:
        # Use provided, but ensure dom still correct (in case reused)
        pass


    if RICH_AVAILABLE:
        console.clear()
        header_text = Text.from_markup(
            f"[bold white]◈ LUMON[/] [dim]│[/] [#4ECDC4]MACRODATA REFINEMENT[/] [dim]│[/] [black on #4ECDC4] {level_name} [/] [dim]│ Refiner: Mark S.[/]"
        )
        console.print(Panel(Align.center(header_text), box=ROUNDED, border_style="#4ECDC4", padding=(0,1)))
        progress_pct = int((idx)/total*100)
        elapsed_bar = "█" * int(progress_pct/5) + "░" * (20 - int(progress_pct/5))
        stats = Table.grid(expand=True)
        stats.add_column(justify="left")
        stats.add_column(justify="center")
        stats.add_column(justify="right")
        timer_txt = f"[bold {'red' if remaining is not None and remaining < 20 else 'yellow'}]⏳ {remaining}s[/]" if remaining is not None else ""
        stats.add_row(
            Text.from_markup(f"[dim]Progress:[/] [bold white]{idx+1}/{total}[/]  [#4ECDC4]{progress_pct}%[/]  {elapsed_bar}"),
            Text.from_markup(timer_txt),
            Text.from_markup(f"[dim]Score:[/] [green]{correct}✓[/] [red]{wrong}✗[/]"),
        )
        console.print(stats)
        console.print(Rule(style="dim"))

        # Build 4 scattered boxes — sizes vary by norm, numbers inside vary, position shuffled
        temper_styles = RICH_TEMPER_STYLES
        temper_names = RICH_TEMPER_NAMES
        temper_keys = RICH_TEMPER_KEYS

        panels = []
        for i in range(4):
            w = raw_ws[i]
            h = raw_hs[i]
            # dots count = density
            dot_count = 2 + int(norm[i] * 10)
            dots = "● " * dot_count
            dots = dots.strip()[:max(4, w-4)]

            inner = Table.grid(padding=(0,0))
            inner.add_column(justify="center")
            # Big number centered — random scale, not % (e.g., 312 not 32%)
            inner.add_row(Text(f"{box_numbers[i]}", style="bold white", justify="center"))
            inner.add_row(Text(dots, style=temper_styles[i], justify="center"))
            if ACT2_BLEED:
                # Memory bleed — outie whisper (dominant whispers Gemma)
                if i == dom:
                    mem = random.choice(["Gemma — remember?", "Ms. Casey is Gemma", "She's alive — Cold Harbor", "Gemma — 2 years"])
                else:
                    mem = random.choice(OUTIE_MEMORIES)
                inner.add_row(Text(f"♡ {mem}", style="italic dim cyan" if i==dom else "italic dim", justify="center"))
            if random.random() < 0.07:
                inner.add_row(Text("↯", style="dim red", justify="center"))

            is_selected = (i == selected)
            # Highlight selected with yellow glow; otherwise temper color
            if is_selected:
                border = "bold yellow"
                title = f"[bold yellow]▶ {temper_names[i]}[/] [yellow]({temper_keys[i].upper()})[/]"
                subtitle = "[yellow]◀ SELECTED — ENTER to refine[/]"
                box_style = HEAVY
            else:
                border = temper_styles[i]
                title = f"[{temper_styles[i]}]{temper_names[i]}[/] [dim]({temper_keys[i].upper()})[/]"
                subtitle = None
                box_style = ROUNDED
            panel = Panel(
                Align.center(inner, vertical="middle"),
                title=title,
                subtitle=subtitle,
                border_style=border,
                box=box_style,
                width=w,
                height=h,
                padding=(1,1),
            )
            panels.append(panel)

        # Shuffle positions — scatter
        order = list(range(4))
        random.shuffle(order)
        shuffled = [panels[i] for i in order]

        # 2x2 grid scattered
        grid = Table(show_header=False, box=None, padding=(1,2), expand=True)
        grid.add_column(justify="center", ratio=1)
        grid.add_column(justify="center", ratio=1)
        # Add random empty spacer rows occasionally for vertical scatter? Keep simple 2 rows
        grid.add_row(Align.center(shuffled[0], vertical="middle"), Align.center(shuffled[1], vertical="middle"))
        grid.add_row(Align.center(shuffled[2], vertical="middle"), Align.center(shuffled[3], vertical="middle"))

        scatter_panel = Panel(
            Align.center(grid),
            title="[bold #4ECDC4]▣  SCATTER  ▣",
            subtitle="[dim]SPACE cycle • ENTER confirm • Biggest BOX = Biggest NUMBER[/]",
            border_style="#4ECDC4",
            box=DOUBLE,
            padding=(1,1),
        )
        console.print(Align.center(scatter_panel))
        console.print()

        # Hint when very turbulent — B forces agree, so no deceit hint needed
        if margin < 0.10:
            console.print(Align.center(Text("Numbers on random scale — ignore the digits, trust the mass.", style="dim italic")))

        footer = Table.grid(expand=True)
        footer.add_column(justify="center")
        footer.add_row(Text.from_markup(
            f"[bold yellow]SPACE[/][dim] cycle  [/][bold yellow]ENTER[/][dim] select  [/][dim]│[/]  "
            f"[#3b82f6]W WOE[/][dim] │ [/][#eab308]F FROLIC[/][dim] │ [/][#f97316]D DREAD[/][dim] │ [/][#ef4444]M MALICE[/][dim]  │ 90s │[/]  [dim][Q] Quit[/]"
        ))
        console.print(Panel(footer, box=ROUNDED, border_style="dim", padding=(0,1)))
        # Show current selection prompt
        sel_name = temper_names[selected]
        sel_style = temper_styles[selected]
        console.print(Text.from_markup(f"► Selected: [{sel_style}]{sel_name}[/]  [dim]— SPACE to cycle, ENTER to refine[/]"), end="")
        sys.stdout.flush()
    else:
        # Fallback ANSI — scattered boxes as ASCII with varying width
        clear()
        print(TEAL + "─" * 62 + RESET)
        print(f"{TEAL}│{RESET} {BOLD}{WHITE}LUMON{RESET} {GRAY}│{RESET} {TEAL}MACRODATA REFINEMENT{RESET} {GRAY}│{RESET} {YELLOW}FILE: {level_name}{RESET}" + " "*(22-len(level_name)) + f"{TEAL}│{RESET}")
        print(TEAL + "─" * 62 + RESET)
        timer_s = f" ⏳ {remaining}s" if remaining is not None else ""
        print(f"  {GRAY}Progress: {idx+1}/{total}  {timer_s}   Score: {correct}✓ {wrong}✗{RESET}")
        print(GRAY + "  Find BIGGEST BOX + BIGGEST NUMBER → W/F/D/M" + RESET)
        print()
        # Show 4 boxes as varying width ascii, shuffled — respect forced biggest
        order = list(range(4))
        random.shuffle(order)
        labels = ["WOE","FROLIC","DREAD","MALICE"]
        keys = ["W","F","D","M"]
        colors = [WO_COLOR, FC_COLOR, DR_COLOR, MA_COLOR]
        # map temper -> w/h via raw_ws/raw_hs (already forced biggest)
        temp_to_w = {i: raw_ws[i] for i in range(4)}
        for row in [order[:2], order[2:]]:
            for idx2 in row:
                w = temp_to_w[idx2] - 4  # ASCII boxes smaller than Rich
                w = max(8, w)
                sel = "★" if idx2 == selected else " "
                col = YELLOW if idx2 == selected else colors[idx2]
                print(col + f"┌{sel}" + "─"*(w-1) + "┐" + RESET + "  ", end="")
            print()
            for idx2 in row:
                w = temp_to_w[idx2] - 4
                w = max(8, w)
                lbl = f"{labels[idx2]}({keys[idx2]})"
                if idx2 == selected:
                    lbl = f"▶{lbl}◀"
                col = YELLOW if idx2 == selected else colors[idx2]
                print(col + f"│{lbl.center(w)}│" + RESET + "  ", end="")
            print()
            for idx2 in row:
                w = temp_to_w[idx2] - 4
                w = max(8, w)
                num_s = f"{box_numbers[idx2]}"
                dots = "●"* (2+int(norm[idx2]*6))
                col = YELLOW if idx2 == selected else colors[idx2]
                print(col + f"│ {num_s} {dots.center(w-4)} │" + RESET + "  ", end="")
            print()
            for idx2 in row:
                w = temp_to_w[idx2] - 4
                w = max(8, w)
                col = YELLOW if idx2 == selected else colors[idx2]
                print(col + "└" + "─"*w + "┘" + RESET + "  ", end="")
            print("\n")
        if ACT2_BLEED:
            # Outie whispers in fallback too
            for i in range(4):
                mem = "Gemma — remember?" if i == dom else random.choice(OUTIE_MEMORIES)
                col = YELLOW if i == selected else colors[i]
                print(col + f"  ♡ {labels[i]} whispers: {mem}" + RESET)
        sel_name = labels[selected]
        print(f"  {YELLOW}Selected: {sel_name}  [SPACE] cycle  [ENTER] select{RESET}")
        print(f"  {WHITE}► SPACE/ENTER:{RESET} ", end="", flush=True)

def run_level(level_idx, act2=False):
    # act2 flag enables memory bleed in render via global ACT2_BLEED
    global ACT2_BLEED
    if act2:
        ACT2_BLEED = True
    file = FILES[level_idx]
    count = file["count"]
    name = file["name"]
    difficulty = level_idx + 1

    clear()
    if RICH_AVAILABLE:
        quote = random.choice(KIER_QUOTES)
        brief = Table.grid(padding=1)
        brief.add_column(justify="center")
        brief.add_row(Text(f"FILE {level_idx+1}/{len(FILES)} — {name}", style="bold #4ECDC4", justify="center"))
        brief.add_row(Text(file['desc'], style="dim italic"))
        brief.add_row(Rule(style="#4ECDC4"))
        brief.add_row(Text(f'"{quote}"', style="italic dim"))
        brief.add_row(Text("— Kier Eagan, Founder", style="dim", justify="center"))
        brief.add_row(Text(""))
        brief.add_row(Text.from_markup(f"[dim]Refinements:[/] [bold white]{count} in 90s[/]   [dim]Requirement:[/] [bold yellow]70%[/]"))
        tip = ['Biggest box = biggest number','Sizes lie when turbulent','Cold Harbor scatters violently','Milton watches the clock','Do not think about Ms. Casey'][level_idx]
        brief.add_row(Text.from_markup(f"[dim]Tip:[/] [italic #4ECDC4]{tip}[/]"))

        panel = Panel(
            Align.center(brief),
            title="[bold white]▣ FILE BRIEFING ▣",
            border_style="#4ECDC4",
            box=ROUNDED,
            padding=(1,3),
        )
        console.print(panel)
        console.print(Align.center(Text("Press any key to initialize file...", style="yellow")))
        getch()
    else:
        print(TEAL + BOLD + f"\n  FILE {level_idx+1}/{len(FILES)} : {name}" + RESET)
        print(GRAY + f"  {file['desc']}" + RESET)
        print(TEAL + "  ─" * 31 + RESET)
        quote = random.choice(KIER_QUOTES)
        print(DIM + ITALIC + f'  "{quote}"' + RESET)
        print(DIM + f"    — Kier Eagan, Founder" + RESET)
        print()
        print(WHITE + f"  Refinements: {count} in 90s" + RESET)
        print(WHITE + f"  Requirement: 70% accuracy" + RESET)
        print(WHITE + f"  Tip: {['Biggest box = biggest number','Sizes lie when turbulent','Cold Harbor scatters violently','Milton watches the clock','Do not think about Ms. Casey'][level_idx]}" + RESET)
        print()
        print(YELLOW + "  Press any key to initialize file..." + RESET)
        getch()

    numbers = [generate_number(difficulty) for _ in range(count)]
    correct = 0
    wrong = 0
    start_time = time.time()
    time_limit = file["time"]

    for idx, (num, norm, dominant, margin) in enumerate(numbers):
        elapsed = time.time() - start_time
        remaining = int(time_limit - elapsed)
        if remaining <= 0:
            clear()
            if RICH_AVAILABLE:
                console.print(Panel(Align.center(Text("FILE TIME EXCEEDED", style="bold red")), border_style="red", box=HEAVY))
                console.print(Align.center(Text("The numbers have become permanently agitated.", style="dim")))
                console.print(Align.center(Text("Milkshake will be disappointed.", style="yellow")))
            else:
                print(RED + BOLD + "\n  FILE TIME EXCEEDED" + RESET)
                print(GRAY + "  The numbers have become permanently agitated." + RESET)
                print(YELLOW + "  Milkshake will be disappointed." + RESET)
            pause(2)
            break

        # Precompute stable scatter for this number (so SPACE doesn't reroll puzzle) — B: always agree, random scale
        dom_stable = dominant
        scale = random.randint(140, 480)
        base_add = random.randint(12, 45)
        box_numbers_stable = []
        for i, n in enumerate(norm):
            v = int(n * scale) + base_add + random.randint(-7, 7)
            v = max(7, v)
            box_numbers_stable.append(v)
        max_other_num = max(box_numbers_stable[i] for i in range(4) if i != dom_stable)
        if box_numbers_stable[dom_stable] <= max_other_num:
            box_numbers_stable[dom_stable] = max_other_num + random.randint(8, 22)
        for i in range(4):
            if i != dom_stable and box_numbers_stable[i] >= box_numbers_stable[dom_stable]:
                box_numbers_stable[i] = box_numbers_stable[dom_stable] - random.randint(6, 14)
        raw_ws_stable = []
        raw_hs_stable = []
        for i, n in enumerate(norm):
            w = 16 + int(n * 18) + random.randint(-1, 1)
            h = 5 + int(n * 7) + random.randint(-1, 1)
            raw_ws_stable.append(max(14, min(34, w)))
            raw_hs_stable.append(max(4, min(11, h)))
        max_other_w = max(raw_ws_stable[i] for i in range(4) if i != dom_stable)
        max_other_h = max(raw_hs_stable[i] for i in range(4) if i != dom_stable)
        if raw_ws_stable[dom_stable] <= max_other_w:
            raw_ws_stable[dom_stable] = min(36, max_other_w + random.randint(3, 5))
        if raw_hs_stable[dom_stable] <= max_other_h:
            raw_hs_stable[dom_stable] = min(12, max_other_h + random.randint(2, 3))
        second_w = sorted(raw_ws_stable, reverse=True)[1] if len(raw_ws_stable) > 1 else max_other_w
        if raw_ws_stable[dom_stable] - second_w < 2:
            raw_ws_stable[dom_stable] = second_w + 2

        selected = 0
        render_number_screen(num, norm, margin, idx, count, name, correct, wrong, remaining, selected, box_numbers_stable, raw_ws_stable, raw_hs_stable)
        if remaining < 15 and remaining > 0 and RICH_AVAILABLE:
            console.print(Align.center(Text(f"⚠  {remaining}s left — hurry, refiner!", style="bold red")))
        elif remaining < 15 and remaining > 0:
            print(RED + f"  ⚠ {remaining}s left!" + RESET)

        while True:
            ch = getch()
            # In raw mode, SPACE=' ', ENTER='\r' or '\n'; also handle termios mapping
            if ch == ' ':
                selected = (selected + 1) % 4
                # re-render with new selection, updated timer, same stable boxes
                elapsed = time.time() - start_time
                remaining = int(time_limit - elapsed)
                if remaining <= 0:
                    clear()
                    if RICH_AVAILABLE:
                        console.print(Panel(Align.center(Text("FILE TIME EXCEEDED", style="bold red")), border_style="red", box=HEAVY))
                    else:
                        print(RED + BOLD + "\n  FILE TIME EXCEEDED" + RESET)
                    pause(1)
                    break
                render_number_screen(num, norm, margin, idx, count, name, correct, wrong, remaining, selected, box_numbers_stable, raw_ws_stable, raw_hs_stable)
                if remaining < 15 and remaining > 0 and RICH_AVAILABLE:
                    console.print(Align.center(Text(f"⚠  {remaining}s left — hurry, refiner!", style="bold red")))
                continue
            if ch in ('\r', '\n'):
                chosen = selected
                is_correct = (chosen == dominant)
                if is_correct:
                    correct += 1
                    if RICH_AVAILABLE:
                        console.print(Text(f" {TEMPER_NAMES[chosen]} ✓", style="bold green"))
                    else:
                        print(GREEN + f" {TEMPER_NAMES[chosen]} ✓" + RESET)
                    try:
                        sys.stdout.write("\a"); sys.stdout.flush()
                    except: pass
                else:
                    wrong += 1
                    if RICH_AVAILABLE:
                        console.print(Text(f" {TEMPER_NAMES[chosen]} ✗  (was {TEMPER_NAMES[dominant]})", style="bold red"))
                        if random.random() < 0.3:
                            console.print(Text("  // The board flickers. Ms. Cobel is observing.", style="dim italic"))
                    else:
                        print(RED + f" {TEMPER_NAMES[chosen]} ✗  (was {TEMPER_NAMES[dominant]})" + RESET)
                        if random.random() < 0.3:
                            print(DIM + "  // The board flickers. Ms. Cobel is observing." + RESET)
                pause(0.65)
                break
            if ch == 'q':
                if RICH_AVAILABLE:
                    console.print(Text("\n  Quitting is not permitted on the Severed Floor.", style="bold red"))
                    console.print(Text("  Please try to enjoy each task equally.", style="dim"))
                else:
                    print(RED + "\n  Quitting is not permitted on the Severed Floor." + RESET)
                    print(GRAY + "  Please try to enjoy each task equally." + RESET)
                pause(1.2)
                # re-render to restore prompt
                render_number_screen(num, norm, margin, idx, count, name, correct, wrong, remaining, selected, box_numbers_stable, raw_ws_stable, raw_hs_stable)
                continue
            if ch in TEMPER_KEYS:
                # still allow direct W/F/D/M as shortcut — instant select
                chosen = TEMPER_KEYS.index(ch)
                is_correct = (chosen == dominant)
                if is_correct:
                    correct += 1
                    if RICH_AVAILABLE:
                        console.print(Text(f" {TEMPER_NAMES[chosen]} ✓", style="bold green"))
                    else:
                        print(GREEN + f" {TEMPER_NAMES[chosen]} ✓" + RESET)
                    try:
                        sys.stdout.write("\a"); sys.stdout.flush()
                    except: pass
                else:
                    wrong += 1
                    if RICH_AVAILABLE:
                        console.print(Text(f" {TEMPER_NAMES[chosen]} ✗  (was {TEMPER_NAMES[dominant]})", style="bold red"))
                        if random.random() < 0.3:
                            console.print(Text("  // The board flickers. Ms. Cobel is observing.", style="dim italic"))
                    else:
                        print(RED + f" {TEMPER_NAMES[chosen]} ✗  (was {TEMPER_NAMES[dominant]})" + RESET)
                        if random.random() < 0.3:
                            print(DIM + "  // The board flickers. Ms. Cobel is observing." + RESET)
                pause(0.65)
                break
            else:
                if RICH_AVAILABLE:
                    console.print(Text("\n  Invalid — SPACE to cycle, ENTER to select.", style="dim"))
                else:
                    print(GRAY + "\n  Invalid — SPACE cycle, ENTER select." + RESET)
                # re-render hint stays, but also show prompt
                continue

    total_done = correct + wrong
    accuracy = (correct / total_done * 100) if total_done else 0
    percent = int(correct / count * 100) if count else 0

    clear()
    if RICH_AVAILABLE:
        # Result panel
        result_grid = Table.grid(padding=0)
        result_grid.add_column(justify="center")
        result_grid.add_row(Text(f"FILE COMPLETE: {name}", style="bold white"))
        result_grid.add_row(Rule(style="#4ECDC4"))
        result_grid.add_row(Text(f"Refined: {correct}/{count}  ({percent}%)", style="white" if percent>=70 else "yellow"))
        result_grid.add_row(Text(f"Accuracy: {accuracy:.1f}%", style="white"))

        if percent >= 70:
            status = Text("✔ FILE REFINED. PRAISE KIER.", style="bold green")
            # progress bar — adapts to Act 1 (5) or Act 2 (3)
            total_files = len(FILES)
            prog = int((level_idx+1)/total_files*20)
            bar = Text()
            bar.append("█"*prog, style="bold #4ECDC4")
            bar.append("░"*(20-prog), style="dim")
            bar.append(f"  {(level_idx+1)}/{total_files}", style="dim")
            reward = random.choice([
                "You receive a Finger Trap.",
                "You receive a Music Dance Experience preview.",
                "Melon Bar allocated.",
                "Ms. Casey congratulates you on your wellness session.",
                "Mr. Milchick nods approvingly.",
            ])
            result_grid.add_row(Text(""))
            result_grid.add_row(status)
            result_grid.add_row(Text(f"Reward: {reward}", style="yellow"))
            result_grid.add_row(Text(""))
            result_grid.add_row(Text("Refinement progress:", style="dim"))
            result_grid.add_row(Align.center(bar))
            console.print(Panel(Align.center(result_grid), border_style="green" if percent>=70 else "yellow", box=ROUNDED, padding=(1,2)))
            if percent >= 70:
                # Hold screen for reading — require keypress
                if level_idx == 2:
                    console.print(Align.center(Text("[Intercom] Ms. Cobel: Mark, please report to Perpetuity Wing.", style="dim italic")))
                console.print()
                console.print(Align.center(Text("Press any key to continue...", style="yellow")))
                getch()
        else:
            status = Text("✖ FILE INCOMPLETE. TEMPERS UNBALANCED.", style="bold red")
            result_grid.add_row(Text(""))
            result_grid.add_row(status)
            result_grid.add_row(Text("The Board requires greater accuracy. Try again, refiner.", style="dim"))
            console.print(Panel(Align.center(result_grid), border_style="red", box=ROUNDED, padding=(1,2)))
            console.print(Align.center(Text("Press [bold yellow]R[/] to retry, [dim]Q to accept failure[/]", style="white")))
            while True:
                ch = getch()
                if ch == 'r':
                    return run_level(level_idx)
                if ch == 'q':
                    console.print(Align.center(Text("You have chosen to proceed with unbalanced tempers. Kier forgives.", style="dim")))
                    pause(1)
                    return False
                if ch in ['\r','\n','y']:
                    return run_level(level_idx)
        return percent >= 70
    else:
        print(TEAL + "─" * 62 + RESET)
        print(f"  {WHITE}FILE COMPLETE: {name}{RESET}")
        print(TEAL + "─" * 62 + RESET)
        print(f"  Refined: {correct}/{count}  ({percent}%)")
        print(f"  Accuracy: {accuracy:.1f}%")
        print()
        if percent >= 70:
            print(GREEN + BOLD + "  ✔ FILE REFINED. PRAISE KIER." + RESET)
            reward = random.choice([
                "You receive a Finger Trap.",
                "You receive a Music Dance Experience preview.",
                "Melon Bar allocated.",
                "Ms. Casey congratulates you on your wellness session.",
                "Mr. Milchick nods approvingly.",
            ])
            print(YELLOW + f"  Reward: {reward}" + RESET)
            print()
            print(GRAY + "  Refinement progress:" + RESET + " ", end="")
            total_files = len(FILES)
            prog = int((level_idx+1)/total_files*20)
            print(GREEN + "█"*prog + GRAY + "░"*(20-prog) + RESET + f" {(level_idx+1)}/{total_files}")
            if level_idx == 2:
                print(DIM + "\n  [Intercom] Ms. Cobel: Mark, please report to Perpetuity Wing." + RESET)
            print(YELLOW + "\n  Press any key to continue..." + RESET)
            getch()
            if name == "COLD HARBOR" and percent >=70:
                return True
            return True
        else:
            print(RED + BOLD + "  ✖ FILE INCOMPLETE. TEMPERS UNBALANCED." + RESET)
            print(GRAY + "  The Board requires greater accuracy. Try again, refiner." + RESET)
            print(YELLOW + "\n  Press R to retry, Q to accept failure..." + RESET)
            while True:
                ch = getch()
                if ch == 'r':
                    return run_level(level_idx)
                if ch == 'q':
                    print(GRAY + "  You have chosen to proceed with unbalanced tempers. Kier forgives." + RESET)
                    pause(1)
                    return False
                if ch in ['y','\r','\n']:
                    return run_level(level_idx)

def waffle_party():
    clear()
    if RICH_AVAILABLE:
        # Flash 2x
        for _ in range(2):
            clear()
            waffle_title = Text("W A F F L E   P A R T Y", style="bold yellow", justify="center")
            subtitle = Text("CONGRATULATIONS, REFINER. ALL FILES REFINED.", style="bold #4ECDC4", justify="center")
            title_panel = Panel(Align.center(subtitle), title="[bold yellow]◎ LUMON INDUSTRIES ◎", border_style="yellow", box=DOUBLE, padding=(0,2))
            console.print(Align.center(waffle_title))
            console.print(title_panel)
            time.sleep(0.38)
            clear()
            waffle_title2 = Text("W A F F L E   P A R T Y", style="bold white", justify="center")
            subtitle2 = Text("CONGRATULATIONS, REFINER. ALL FILES REFINED.", style="bold yellow", justify="center")
            title_panel2 = Panel(Align.center(subtitle2), title="[bold white]◎ LUMON INDUSTRIES ◎", border_style="white", box=DOUBLE, padding=(0,2))
            console.print(Align.center(waffle_title2))
            console.print(title_panel2)
            time.sleep(0.38)

        clear()
        console.print(Align.center(Text("W A F F L E   P A R T Y", style="bold yellow")))
        console.print(Panel(Align.center(Text("★  COLD HARBOR COMPLETE  ★", style="bold #4ECDC4")), border_style="#4ECDC4", box=ROUNDED))
        console.print()

        waffle_art = Text(
            '                  .-"\'"-\n'
            '                 / .--. \\\n'
            '                / /    \\ \\\n'
            '                | |    | |\n'
            '                | |.-""-.|\n'
            '               ///`.::::.`\\\n'
            '              ||| ::/  \\:: ;\n'
            '              ||; ::\\__/:: ;\n'
            '               \\\\ \'::::\' /\n'
            '                `=\':-..-\'`\n'
            '                 _.-\'``-._\n'
            '               .-\'  WAFFLE  \'-\n'
            '              /  .--. .--.  \\\n'
            '              |  |  | |  |  |  MELON BAR + EGGS + DEFIANT JAZZ\n'
            '               \\  \'--\' \'--\'  /\n'
            '                `\'---------\'`', style="yellow"
        )
        waffle_panel = Panel(
            Align.center(waffle_art),
            title="[yellow]◎ Waffle Service ◎",
            border_style="yellow",
            box=ROUNDED,
            padding=(1,2),
        )
        console.print(Align.center(waffle_panel))
        console.print(Rule(style="#4ECDC4"))
        console.print(Align.center(Text('Mr. Milchick: "You have done excellent work today, Mark. Kier is proud."', style="italic white")))
        console.print(Align.center(Text('Kier Eagan: "Every time you find yourself in a place of darkness, see me."', style="dim italic")))
        console.print()

        # Defiant Jazz
        dances = [
            "   o/  \\(o)   \\o/   ",
            "   /\\_  / \\  _/\\_  ",
            "   o\\  /o\\  o/  \\o  ",
            "   / \\  / \\  /\\_/  ",
        ]
        console.print(Panel(Align.center(Text("♪ DEFIANT JAZZ INITIATED ♪", style="bold yellow")), border_style="yellow", box=ROUNDED))
        console.print(Align.center(Text("(The Music Dance Experience™ is underway)", style="dim")))

        try:
            for i in range(28):
                frame = dances[i % len(dances)]
                # Use live single line
                jazz = Text.from_markup(f"[#4ECDC4]{frame}[/]  [yellow]♪♫[/] [white]Mark S. dances defiantly[/] [yellow]♫♪[/]")
                # Overwrite line via console
                console.print(Align.center(jazz), end="\r")
                time.sleep(0.16)
                if i % 2 == 0:
                    try:
                        sys.stdout.write("\a"); sys.stdout.flush()
                    except: pass
                # Move cursor up one line to overwrite (rich handles)
                # Instead just print new line and clear via carriage return
                if i < 27:
                    # Erase line by printing enough spaces? Simpler: just continue, let scroll — but we want animation
                    # Use console out with soft overwrite: clear line
                    sys.stdout.write("\033[1A\033[2K")
        except KeyboardInterrupt:
            pass
        console.print()
        console.print()

        rewards = Table.grid(padding=(0,1))
        rewards.add_column()
        rewards.add_row(Text("Your outie would be so proud. Or would he?", style="bold #4ECDC4"))
        rewards.add_row(Text(""))
        rewards.add_row(Text("You are granted:", style="bold white"))
        rewards.add_row(Text(" • One (1) Waffle Party", style="yellow"))
        rewards.add_row(Text(" • One (1) Melon Bar Party (with honeydew THIS time)", style="yellow"))
        rewards.add_row(Text(" • Permission to visit the Perpetuity Wing after hours", style="yellow"))
        rewards.add_row(Text(" • A thumb trap for Helly", style="yellow"))
        console.print(Panel(rewards, title="[bold green]Praise Kier[/]", border_style="green", box=ROUNDED, padding=(1,2)))
        console.print(Align.center(Text("Lumon Industries thanks you for your service. Work is mysterious and important.", style="dim")))
        console.print(Align.center(Text("[System] Save your progress? It is already saved. You cannot leave.", style="dim italic")))

        kier = Text(
            "          .--.\n"
            "         /    \\\n"
            "        | ^  ^ |   Kier smiles upon you.\n"
            "        |  ◡   |\n"
            "         \\ -- /\n"
            "          '--'",
            style="white"
        )
        console.print(Align.center(kier))
        console.print(Align.center(Text("Press any key to return to the Severed Floor (or Q to exit)...", style="yellow")))
        getch()
    else:
        clear()
        for _ in range(2):
            clear()
            print(YELLOW + BOLD + r"""
   █     █  ▄▀  █▀▀ █▀▀ █   █▀▀   █▀█  ▄▀▄ █▀█ ▀█▀ █ █
   █ █ █ █ █   █▀▀ █▀▀ █   █▀▀   █▀▀ █ █ █▀█  █  ▀█▀
   ▀ ▀ ▀ ▀  ▀  ▀   ▀   ▀▀▀ ▀▀▀   ▀   ▀ ▀ ▀ ▀  ▀   ▀
""" + RESET)
            print(GREEN + "        CONGRATULATIONS, REFINER. ALL FILES REFINED." + RESET)
            time.sleep(0.4)
            clear()
            print(WHITE + BOLD + r"""
   █     █  ▄▀  █▀▀ █▀▀ █   █▀▀   █▀█  ▄▀▄ █▀█ ▀█▀ █ █
   █ █ █ █ █   █▀▀ █▀▀ █   █▀▀   █▀▀ █ █ █▀█  █  ▀█▀
   ▀ ▀ ▀ ▀  ▀  ▀   ▀   ▀▀▀ ▀▀▀   ▀   ▀ ▀ ▀ ▀  ▀   ▀
""" + RESET)
            print(YELLOW + "        CONGRATULATIONS, REFINER. ALL FILES REFINED." + RESET)
            time.sleep(0.4)
        clear()
        print(YELLOW + BOLD + r"""
   █     █  ▄▀  █▀▀ █▀▀ █   █▀▀   █▀█  ▄▀▄ █▀█ ▀█▀ █ █
   █ █ █ █ █   █▀▀ █▀▀ █   █▀▀   █▀▀ █ █ █▀█  █  ▀█▀
   ▀ ▀ ▀ ▀  ▀  ▀   ▀   ▀▀▀ ▀▀▀   ▀   ▀ ▀ ▀ ▀  ▀   ▀
""" + RESET)
        print(GREEN + BOLD + "              ★  COLD HARBOR COMPLETE  ★" + RESET)
        print()
        waffle = r"""
                  .-"'"-.
                 / .--. \
                / /    \ \
                | |    | |
                | |.-""-.|
               ///`.::::.`\
              ||| ::/  \:: ;
              ||; ::\__/:: ;
               \\\ '::::' /
                `=':-..-'`
                 _.-'``-._
               .-'  WAFFLE  '-.
              /  .--. .--.  \
              |  |  | |  |  |  MELON BAR + EGGS + DEFIANT JAZZ
               \  '--' '--'  /
                `'---------'`
"""
        print(YELLOW + waffle + RESET)
        print(TEAL + "  ─" * 31 + RESET)
        print_slow(WHITE + '  Mr. Milchick: "You have done excellent work today, Mark. Kier is proud."' + RESET, 0.02)
        print()
        print_slow(GRAY + '  Kier Eagan appears in a vision:' + RESET, 0.03)
        print_slow(ITALIC + DIM + '  "Every time you find yourself in a place of darkness, see me. I shall be there."' + RESET, 0.025)
        print()
        dances = [
            r"   o/  \(o)   \o/   ",
            r"   /\_  / \  _/\_  ",
            r"   o\  /o\  o/  \o  ",
            r"   / \  / \  /\_/  ",
        ]
        print(YELLOW + BOLD + "  ♪ DEFIANT JAZZ INITIATED ♪" + RESET)
        print(GRAY + "  (The Music Dance Experience™ is underway)" + RESET)
        try:
            for i in range(24):
                frame = dances[i % len(dances)]
                sys.stdout.write("\r  " + TEAL + frame + "  " + YELLOW + "♪♫ " + WHITE + "Mark S. dances defiantly" + RESET + " " + YELLOW + "♫♪" + RESET + "   ")
                sys.stdout.flush()
                time.sleep(0.18)
                if i % 2 == 0:
                    sys.stdout.write("\a"); sys.stdout.flush()
        except KeyboardInterrupt:
            pass
        print("\n")
        print(GREEN + BOLD + "  Your outie would be so proud. Or would he?" + RESET)
        print()
        print(WHITE + "  You are granted:" + RESET)
        print(YELLOW + "   • One (1) Waffle Party" + RESET)
        print(YELLOW + "   • One (1) Melon Bar Party (with honeydew THIS time)" + RESET)
        print(YELLOW + "   • Permission to visit the Perpetuity Wing after hours" + RESET)
        print(YELLOW + "   • A thumb trap for Helly" + RESET)
        print()
        print(GRAY + "  Lumon Industries thanks you for your service. Work is mysterious and important." + RESET)
        print(GRAY + "  ─" * 31 + RESET)
        print(DIM + "  [System] Save your progress? It is already saved. You cannot leave." + RESET)
        print()
        kier = r"""
          .--.
         /    \
        | ^  ^ |
        |  ◡   |   Kier smiles upon you.
         \ -- /
          '--'
    """
        print(WHITE + kier + RESET)
        print(YELLOW + "  Press any key to continue..." + RESET)
        getch()

def outie_intro():
    clear()
    if RICH_AVAILABLE:
        # Split portrait + file
        portrait = Text(
            "      .--.\"\"\"--.\n"
            "    .'  o   o  '.\n"
            "   /   ●     ●   \\\n"
            "  |         ◡     |\n"
            "  |  Mark Scout   |\n"
            "   \\   \\___/   /\n"
            "    '.  .---.  .'\n"
            "      '--'   '--'",
            style="white"
        )
        details = Table.grid(padding=(0,1))
        details.add_column(style="dim", justify="right")
        details.add_column(style="white")
        details.add_row("Name:", "Mark Scout — Kier Township, PE")
        details.add_row("Age:", "39  •  History Teacher (on leave)")
        details.add_row("Family:", "Devon (sister) • Ricken (bro-in-law) • Eleanor (niece)")
        details.add_row("Spouse:", "[bold #ef4444]Gemma Scout — presumed dead 2 years[/]")
        details.add_row("Status:", "[yellow]Reintegrated* — Petey's tape + Reghabi[/]")
        details.add_row("", "")
        details.add_row("Note:", "[italic dim]\"You asked to be severed so you could forget Gemma.\nYou asked to see her again.\" — Reghabi[/]")
        file_grid = Table.grid(expand=True)
        file_grid.add_column(ratio=1)
        file_grid.add_column(ratio=2)
        file_grid.add_row(Align.center(portrait), Align.center(details))
        console.print(Panel(file_grid, title="[bold white]◎ LUMON — OUTIE RECOVERY FILE // RESTRICTED ◎", subtitle="[dim]One year later...  External Access Granted[/]", border_style="#ef4444", box=DOUBLE, padding=(1,2)))
        console.print()
        console.print(Panel(
            Text.from_markup(
                "One year after Cold Harbor, you are [bold white]Mark Scout[/] on the outside.\n"
                "Reghabi reintegrated you. You remember [bold #4ECDC4]BOTH[/] lives at once.\n"
                "[dim]Your innie refined Gemma. Your outie loved her. The Board lied.[/]\n\n"
                "[bold yellow]Twist:[/] Boxes now bleed [italic]outie memories[/]. A number may flicker into a name —\n"
                "[white]Gemma[/], [white]Devon[/], [white]Ms. Casey[/] — size still tells the truth, but memories distract.\n"
                "Find the biggest BOX again — even when it whispers someone you know."
            ),
            title="[bold #ef4444]REINTEGRATION BRIEFING[/]",
            border_style="#ef4444",
            box=ROUNDED,
            padding=(1,2),
        ))
        console.print(Align.center(Text("Press any key to meet your innie — and meet Gemma...", style="yellow")))
        getch()
    else:
        print(TEAL + BOLD + "  OUTIE FILE: MARK SCOUT" + RESET)
        print(GRAY + "  One year later. Reghabi reintegrated you." + RESET)
        print(WHITE + "  You remember both lives. Boxes now bleed memories (Gemma, Devon...)" + RESET)
        print(YELLOW + "  Press any key to continue..." + RESET)
        getch()

def run_act2_level(level_idx):
    # Wrapper: run level from ACT2_FILES but with memory-bleed rendering
    # Temporarily swap FILES and set act2 flag via global
    global FILES
    orig = FILES
    FILES = ACT2_FILES
    # We need to tell render to add bleed — set global flag
    global ACT2_BLEED
    ACT2_BLEED = True
    try:
        return run_level(level_idx, act2=True)
    finally:
        FILES = orig
        ACT2_BLEED = False

def reintegration_finale():
    clear()
    if RICH_AVAILABLE:
        console.print(Panel(Align.center(Text("REINTEGRATION COMPLETE — BOTH MARKS REMEMBER", style="bold #ef4444")), border_style="#ef4444", box=DOUBLE))
        # Split-screen two Marks — clean centered faces + labels (fixed odd skew)
        two_marks = Table.grid(expand=True, padding=1)
        two_marks.add_column(justify="center", ratio=1)
        two_marks.add_column(justify="center", ratio=1)
        # Innie — severed, confused (^ ^), teal
        innie_face = Text("   .--.\n  /    \\\n | ^  ^ |\n |  ◡   |\n  \\ -- /\n   '--'", style="#4ECDC4", justify="center")
        innie_info = Text.from_markup("[bold #4ECDC4]INNIE[/]\n[white]Mark S.[/]\n[dim]Severed Floor[/]\n[italic #4ECDC4]\"Who is\nGemma?\"[/]", justify="center")
        innie_content = Table.grid(padding=0)
        innie_content.add_column(justify="center")
        innie_content.add_row(innie_face)
        innie_content.add_row(Text("", style="dim"))
        innie_content.add_row(innie_info)
        innie_panel = Panel(Align.center(innie_content), border_style="#4ECDC4", box=ROUNDED, title="[bold #4ECDC4]◯ INNIE ◯", padding=(1,2))
        # Outie — whole, aware (● ●), red
        outie_face = Text("   .--.\n  /    \\\n | ●  ● |\n |  ◡   |\n  \\ -- /\n   '--'", style="#ef4444", justify="center")
        outie_info = Text.from_markup("[bold #ef4444]OUTIE[/]\n[white]Mark Scout[/]\n[dim]Outside[/]\n[italic #ef4444]\"She's\n alive.\"[/]", justify="center")
        outie_content = Table.grid(padding=0)
        outie_content.add_column(justify="center")
        outie_content.add_row(outie_face)
        outie_content.add_row(Text("", style="dim"))
        outie_content.add_row(outie_info)
        outie_panel = Panel(Align.center(outie_content), border_style="#ef4444", box=ROUNDED, title="[bold #ef4444]● OUTIE ●", padding=(1,2))
        two_marks.add_row(Align.center(innie_panel), Align.center(outie_panel))
        console.print(Align.center(two_marks))
        console.print()
        console.print(Panel(
            Text.from_markup(
                "[bold white]You meet yourself in the hallway that was never there.[/]\n"
                "[dim]Innie Mark S. stares at Outie Mark Scout through the glass.[/]\n"
                "[#4ECDC4]Innie:[/] \"Were we trying to forget her or find her?\"\n"
                "[#ef4444]Outie:[/] \"Both. Cold Harbor was never a file. It was a person.\"\n\n"
                "[yellow]Ms. Casey — Gemma — steps between you.[/] She remembers neither and both.\n"
                "[dim]The Board's voice fades: \"Praise Kier.\" You both say: \"Praise Gemma.\"[/]"
            ),
            title="[bold yellow]◎ THE TWIN MARKS ◎",
            border_style="yellow",
            box=ROUNDED,
            padding=(1,2),
        ))
        # Defiant jazz with two marks
        console.print(Align.center(Text("♪ The two Marks dance — defiantly, together ♪", style="bold yellow")))
        try:
            for i in range(18):
                left = "o/  \\(o)" if i%2==0 else "\\o/  o/"
                right = "\\(o)  \\o/" if i%2==0 else "o/   o\\"
                line = Text.from_markup(f"[#4ECDC4]{left}[/]   [yellow]♡ Gemma ♡[/]   [#ef4444]{right}[/]")
                console.print(Align.center(line))
                time.sleep(0.18)
                if i < 17:
                    sys.stdout.write("\033[1A\033[2K")
        except KeyboardInterrupt:
            pass
        console.print()
        console.print(Panel(
            Text.from_markup(
                "[bold green]You chose reintegration. You are whole.[/]\n"
                "[white]Granted:[/]\n"
                "[yellow] • One (1) Reintegrated Memory — Gemma is alive[/]\n"
                "[yellow] • One (1) Walkout — Innie and Outie leave together[/]\n"
                "[yellow] • One (1) Final Waffle Party — for two[/]\n"
                "[dim]Lumon never owned you. Kier did not own you.[/]"
            ),
            title="[bold white]Praise Gemma[/]",
            border_style="green",
            box=ROUNDED,
            padding=(1,2),
        ))
        console.print(Align.center(Text("Press any key to wake up — as one...", style="yellow")))
        getch()
    else:
        print(GREEN + BOLD + "  REINTEGRATION COMPLETE — You are whole." + RESET)
        print(WHITE + "  Innie Mark S. meets Outie Mark Scout. Gemma is alive." + RESET)
        print(YELLOW + "  Press any key..." + RESET)
        getch()

def main():
    try:
        splash_screen()
        for i in range(5):
            success = run_level(i)
            if not success and i == 4:
                if RICH_AVAILABLE:
                    console.print(Align.center(Text("Cold Harbor remains incomplete. The Board is watching.", style="bold red")))
                    console.print(Align.center(Text("Try again? (R)", style="yellow")))
                else:
                    print(RED + "\n  Cold Harbor remains incomplete. The Board is watching." + RESET)
                    print(GRAY + "  Try again? (R)" + RESET)
                ch = getch()
                if ch == 'r':
                    run_level(i)
        waffle_party()
        # --- One year later branching ---
        clear()
        if RICH_AVAILABLE:
            console.print(Panel(
                Text.from_markup(
                    "[bold white]COLD HARBOR is refined. But Lumon is not done with you.[/]\n"
                    "[dim]Outside, a year has passed. Reghabi found you.[/]\n\n"
                    "[bold yellow]One year later...[/] Do you want to meet your [bold #ef4444]outie[/]?\n"
                    "[dim]See what your outie remembers — and who Gemma really is.[/]"
                ),
                title="[bold #ef4444]◎  ONE YEAR LATER...  ◎",
                border_style="#ef4444",
                box=DOUBLE,
                padding=(1,2),
            ))
            console.print(Align.center(Text("[bold yellow][Y] One year later...[/]  [dim]— meet your outie + Gemma  │  [white][N] Praise Kier and exit[/]", style="white")))
            console.print(Align.center(Text("[dim]SPACE/ENTER also work — Y to continue, N to wake up[/]", style="dim")))
        else:
            print(YELLOW + BOLD + "  ONE YEAR LATER..." + RESET)
            print(WHITE + "  Do you want to meet your outie? [Y]es / [N]o" + RESET)
        ch = getch()
        if ch == 'y' or ch == '\r' or ch == '\n' or ch == ' ':
            # Player chose Act 2
            outie_intro()
            act2_ok = True
            for j in range(len(ACT2_FILES)):
                ok = run_act2_level(j)
                if not ok and j == len(ACT2_FILES)-1:
                    if RICH_AVAILABLE:
                        console.print(Align.center(Text("Reintegration incomplete. The Board still watches.", style="bold red")))
                    else:
                        print(RED + "  Reintegration incomplete." + RESET)
                    ch2 = getch()
                    if ch2 == 'r':
                        run_act2_level(j)
                    else:
                        act2_ok = False
                        break
            if act2_ok:
                reintegration_finale()
            clear()
            if RICH_AVAILABLE:
                console.print(Panel(Align.center(Text("Session terminated. You are whole. Praise Gemma.", style="bold green")), border_style="green", box=ROUNDED))
                console.print(Align.center(Text("Run lumon again to sever another day.", style="dim")))
            else:
                print(GREEN + "  Session terminated. You are whole. Praise Gemma." + RESET)
        else:
            clear()
            if RICH_AVAILABLE:
                console.print(Panel(Align.center(Text("Session terminated. Praise Kier.", style="bold #4ECDC4")), border_style="#4ECDC4", box=ROUNDED))
                console.print(Align.center(Text("Run lumon again to refine another day.", style="dim")))
            else:
                print(GREEN + "  Session terminated. Praise Kier." + RESET)
                print(GRAY + "  Run ./lumon.py again to refine another day." + RESET)
    except KeyboardInterrupt:
        clear()
        if RICH_AVAILABLE:
            console.print(Panel(Align.center(Text("Ms. Cobel: Mark, you can't leave. The work isn't done.", style="yellow")), border_style="yellow", box=ROUNDED))
            console.print(Align.center(Text("(Session interrupted. Praise Kier.)", style="dim")))
        else:
            print(YELLOW + "\n  [Intercom] Ms. Cobel: Mark, you can't leave. The work isn't done." + RESET)
            print(GRAY + "  (Session interrupted. Praise Kier.)" + RESET)
        sys.exit(0)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help", "help"):
        print("LUMON INDUSTRIES // MACRODATA REFINEMENT SIMULATOR — Rich CRT Edition")
        print("Usage: ./lumon.py  |  python3 lumon.py  |  lumon")
        print("")
        print("Keyboard: SPACE cycle • ENTER select  (W/F/D/M also work)")
        print("Goal: Biggest BOX + Biggest NUMBER always agree — numbers on random scale each round")
        print("90s per file, 5 files. Rich TUI with ANSI fallback. Praise Kier.")
        sys.exit(0)
    main()

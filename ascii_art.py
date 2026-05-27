#!/usr/bin/env python3
"""
╔══════════════════════════════════════╗
║      ASCII Art Generator  🎨         ║
║   Type text → get big bold art!      ║
╚══════════════════════════════════════╝
"""

import sys
import os
import random
from datetime import datetime

try:
    import pyfiglet
    from colorama import init, Fore, Back, Style
    init(autoreset=True)
except ImportError:
    print("Missing dependencies. Run: pip3 install pyfiglet colorama")
    sys.exit(1)


# ── Curated font selection ──────────────────────────────────────────────────

FONTS = {
    "1": ("big",        "Big & Bold"),
    "2": ("banner3",    "Banner"),
    "3": ("slant",      "Slant"),
    "4": ("3-d",        "3D Block"),
    "5": ("doom",       "Doom"),
    "6": ("epic",       "Epic"),
    "7": ("alligator2", "Alligator"),
    "8": ("larry3d",    "Larry 3D"),
    "r": ("",           "🎲 Random"),
}

COLORS = {
    "1": (Fore.CYAN,    "Cyan"),
    "2": (Fore.GREEN,   "Green"),
    "3": (Fore.YELLOW,  "Yellow"),
    "4": (Fore.RED,     "Red"),
    "5": (Fore.MAGENTA, "Magenta"),
    "6": (Fore.WHITE,   "White"),
    "7": (Fore.BLUE,    "Blue"),
    "r": ("",           "🎲 Random"),
}

ALL_COLORS = [Fore.CYAN, Fore.GREEN, Fore.YELLOW, Fore.RED,
              Fore.MAGENTA, Fore.WHITE, Fore.BLUE]
ALL_FONT_KEYS = [k for k in FONTS if k != "r"]


# ── Helpers ─────────────────────────────────────────────────────────────────

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def header():
    print(Fore.CYAN + Style.BRIGHT + "╔══════════════════════════════════════╗")
    print(Fore.CYAN + Style.BRIGHT + "║  🎨  ASCII Art Generator             ║")
    print(Fore.CYAN + Style.BRIGHT + "╚══════════════════════════════════════╝")
    print()


def divider():
    print(Fore.WHITE + Style.DIM + "─" * 42)


def render(text: str, font: str, color) -> str:
    """Render text as ASCII art and return the colored string."""
    try:
        art = pyfiglet.figlet_format(text, font=font)
    except pyfiglet.FontNotFound:
        art = pyfiglet.figlet_format(text, font="big")
    return color + Style.BRIGHT + art + Style.RESET_ALL


def pick_font() -> tuple[str, str]:
    """Interactive font picker. Returns (font_name, label)."""
    print(Fore.YELLOW + Style.BRIGHT + "  Choose a font:\n")
    for key, (_, label) in FONTS.items():
        print(f"  {Fore.WHITE}[{key}]{Style.RESET_ALL}  {label}")
    print()
    while True:
        choice = input(Fore.CYAN + "  Font [1-8 or r]: " + Style.RESET_ALL).strip().lower()
        if choice in FONTS:
            if choice == "r":
                rand_key = random.choice(ALL_FONT_KEYS)
                return FONTS[rand_key][0], FONTS[rand_key][1] + " (random)"
            return FONTS[choice]
        print(Fore.RED + "  ⚠  Please enter a number 1–8 or 'r'.")


def pick_color() -> tuple:
    """Interactive color picker. Returns (colorama_color, label)."""
    print(Fore.YELLOW + Style.BRIGHT + "\n  Choose a color:\n")
    for key, (color, label) in COLORS.items():
        swatch = color + "██" + Style.RESET_ALL if color else ""
        print(f"  {Fore.WHITE}[{key}]{Style.RESET_ALL}  {swatch}  {label}")
    print()
    while True:
        choice = input(Fore.CYAN + "  Color [1-7 or r]: " + Style.RESET_ALL).strip().lower()
        if choice in COLORS:
            if choice == "r":
                rand = random.choice(ALL_COLORS)
                return rand, "Random"
            return COLORS[choice]
        print(Fore.RED + "  ⚠  Please enter a number 1–7 or 'r'.")


def save_art(text: str, art_plain: str, font_label: str):
    """Save the art (without ANSI codes) to a .txt file."""
    safe_name = "".join(c if c.isalnum() or c in " _-" else "_" for c in text)[:30].strip()
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"art_{safe_name}_{ts}.txt"
    filepath = os.path.join(os.path.dirname(__file__), "saved", filename)
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    with open(filepath, "w") as f:
        f.write(f"Text  : {text}\n")
        f.write(f"Font  : {font_label}\n")
        f.write(f"Saved : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("─" * 60 + "\n\n")
        f.write(art_plain)

    print(Fore.GREEN + f"\n  ✅  Saved to: ascii-art-generator/saved/{filename}")
    return filepath


def preview_all_fonts(text: str):
    """Show the text rendered in every curated font."""
    clear()
    header()
    print(Fore.YELLOW + Style.BRIGHT + f"  Previewing all fonts for: \"{text}\"\n")
    colors = ALL_COLORS
    for i, key in enumerate(ALL_FONT_KEYS):
        font_name, label = FONTS[key]
        color = colors[i % len(colors)]
        print(color + Style.BRIGHT + f"  ── {label} ──" + Style.RESET_ALL)
        try:
            art = pyfiglet.figlet_format(text[:12], font=font_name)  # cap length for preview
        except pyfiglet.FontNotFound:
            art = pyfiglet.figlet_format(text[:12], font="big")
        for line in art.splitlines():
            print(color + "  " + line)
        print()

    input(Fore.WHITE + Style.DIM + "\n  Press Enter to continue… " + Style.RESET_ALL)


# ── Main loop ────────────────────────────────────────────────────────────────

def main():
    clear()
    header()

    # Splash art
    splash = pyfiglet.figlet_format("ASCII  Art", font="slant")
    for line in splash.splitlines():
        if line.strip():
            print(Fore.CYAN + Style.BRIGHT + "  " + line)
    print()
    divider()
    print(Fore.WHITE + Style.DIM + "  Commands:  [p] preview all fonts  [s] save  [q] quit\n")

    last_text = None
    last_font_name = None
    last_font_label = None

    while True:
        # 1. Get text
        try:
            text = input(Fore.YELLOW + Style.BRIGHT + "  Enter text: " + Style.RESET_ALL).strip()
        except (KeyboardInterrupt, EOFError):
            print(Fore.CYAN + "\n\n  Bye! 👋\n")
            break

        if not text:
            continue
        if text.lower() == "q":
            print(Fore.CYAN + "\n  Bye! 👋\n")
            break

        # 2. Preview all fonts shortcut
        if text.lower() == "p":
            try:
                preview_text = input(Fore.CYAN + "  Text to preview: " + Style.RESET_ALL).strip()
            except (KeyboardInterrupt, EOFError):
                continue
            if preview_text:
                preview_all_fonts(preview_text)
            clear()
            header()
            divider()
            print(Fore.WHITE + Style.DIM + "  Commands:  [p] preview all fonts  [s] save  [q] quit\n")
            continue

        # 3. Save last rendered art shortcut
        if text.lower() == "s":
            if last_text and last_font_name:
                art_plain = pyfiglet.figlet_format(last_text, font=last_font_name)
                save_art(last_text, art_plain, last_font_label)
            else:
                print(Fore.YELLOW + "  ⚠  Nothing to save yet — render some art first.\n")
            continue

        # 4. Pick font & color
        print()
        divider()
        font_name, font_label = pick_font()
        color, color_label = pick_color()

        # 5. Render
        clear()
        header()
        divider()
        art_colored = render(text, font_name, color)
        for line in art_colored.splitlines():
            print("  " + line)
        divider()
        print(Fore.WHITE + Style.DIM + f"  Font: {font_label}   Color: {color_label}")
        print()

        # Track last rendered art for the [s] save shortcut
        last_text = text
        last_font_name = font_name
        last_font_label = font_label

        # 6. Save?
        try:
            save_choice = input(Fore.CYAN + "  Save to file? [y/N]: " + Style.RESET_ALL).strip().lower()
        except (KeyboardInterrupt, EOFError):
            save_choice = "n"

        if save_choice == "y":
            art_plain = pyfiglet.figlet_format(text, font=font_name)
            save_art(text, art_plain, font_label)

        print()
        divider()
        print(Fore.WHITE + Style.DIM + "  Commands:  [p] preview all fonts  [s] save  [q] quit\n")


if __name__ == "__main__":
    main()

import os
import sys

BANNER_LINES = [
    "██╗   ██╗████████╗      ███████╗██╗   ██╗███╗   ██╗ ██████╗ ██████╗ ███████╗██╗███████╗███████╗",
    "╚██╗ ██╔╝╚══██╔══╝      ██╔════╝╚██╗ ██╔╝████╗  ██║██╔═══██╗██╔══██╗██╔════╝██║╚══███╔╝██╔════╝",
    " ╚████╔╝    ██║   █████╗███████╗ ╚████╔╝ ██╔██╗ ██║██║   ██║██████╔╝███████╗██║  ███╔╝ █████╗  ",
    "  ╚██╔╝     ██║   ╚════╝╚════██║  ╚██╔╝  ██║╚██╗██║██║   ██║██╔═══╝ ╚════██║██║ ███╔╝  ██╔══╝  ",
    "   ██║      ██║         ███████║   ██║   ██║ ╚████║╚██████╔╝██║     ███████║██║███████╗███████╗",
    "   ╚═╝      ╚═╝         ╚══════╝   ╚═╝   ╚═╝  ╚═══╝ ╚═════╝ ╚═╝     ╚══════╝╚═╝╚══════╝╚══════╝",
]

# Yellow -> Orange -> Crimson/Red stops matching the banner palette
STOPS = [
    (255, 214, 70),
    (255, 140, 26),
    (235, 58, 36),
]


def _lerp_color(c1: tuple[int, int, int], c2: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    return (
        int(c1[0] + (c2[0] - c1[0]) * t),
        int(c1[1] + (c2[1] - c1[1]) * t),
        int(c1[2] + (c2[2] - c1[2]) * t),
    )


def _gradient_char(ch: str, ratio: float) -> str:
    if ch == " ":
        return " "
    scaled = ratio * (len(STOPS) - 1)
    idx = min(int(scaled), len(STOPS) - 2)
    local_t = scaled - idx
    r, g, b = _lerp_color(STOPS[idx], STOPS[idx + 1], local_t)
    return f"\033[38;2;{r};{g};{b}m{ch}"


def _enable_windows_ansi() -> None:
    if os.name == "nt":
        os.system("")


def print_banner() -> None:
    _enable_windows_ansi()
    reset = "\033[0m"
    for line in BANNER_LINES:
        width = max(len(line) - 1, 1)
        colored = "".join(_gradient_char(ch, i / width) for i, ch in enumerate(line))
        sys.stdout.write(colored + reset + "\n")
    sys.stdout.write(f"\033[38;2;201;209;217m  AI YouTube Video Summarizer CLI{reset}\n\n")
    sys.stdout.flush()
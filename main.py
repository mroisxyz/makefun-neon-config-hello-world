import os

ENTRY = "I gave hello world 400 lines of config because one of us should be immortal."
GATE_MAX = 300


def render(text: str) -> str:
    text = " ".join(text.split())
    if not text:
        raise SystemExit("empty entry")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > GATE_MAX:
        raise SystemExit(f"entry too long: {len(text)} > {GATE_MAX}")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(render(ENTRY))


if __name__ == "__main__":
    main()

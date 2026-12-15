from pathlib import Path

ENTRY = """Clean a messy list into one deduped line (Google Sheets / Excel 365), paste in B2:
=TEXTJOIN(", ",TRUE,UNIQUE(FILTER(MAP(A2:A100,LAMBDA(x,TRIM(x))),MAP(A2:A100,LAMBDA(x,TRIM(x)))<>"")))

Example (A2:A6 -> B2):
" Ana " | ana@mail.com | (blank) | "Ana" | Budi  =>  Ana, ana@mail.com, Budi

Use when: a form, import, or copy-paste leaves names/emails/tags with stray spaces, blanks, and duplicates you would otherwise fix by hand row by row.

Error checklist:
- #CALC!/#VALUE!: every cell blank or error; check A2:A100 really holds the list.
- Duplicates remain: "Ana" vs "ana" differ by case; wrap values in LOWER(...) if case should not matter.
- Numbers turn to text: TRIM makes text; use it for labels, not amounts you must sum.
- Wrong range: extend A100 past your last row, or new rows silently drop out."""


def validate(entry: str) -> str:
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if len(entry) > 1000:
        raise ValueError(f"entry is {len(entry)} characters; limit is 1000")
    for part in ("=TEXTJOIN", "Example", "Use when:", "Error checklist:"):
        if part not in entry:
            raise ValueError(f"entry is missing its {part} part")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()

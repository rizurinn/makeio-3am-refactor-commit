from pathlib import Path

ENTRY = (
    "refactor: replaced the cache with a promise; "
    "it is faster in every benchmark I imagined and wrong only on Tuesdays"
)

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")

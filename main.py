from pathlib import Path

excuse = "My alarm did its job; I negotiated with it in my sleep and, regrettably, my subconscious is an terrifyingly good lawyer."
dest = Path("/output")
dest.mkdir(parents=True, exist_ok=True)
(dest / "entry.txt").write_text(excuse, encoding="utf-8")
print(excuse)

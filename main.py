import os
from pathlib import Path


text = "4 thick potato rounds, 80g butter, 250ml chicken stock: sear deep gold, braise till the stock reduces to a glossy glaze — steakhouse fondant."

output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
output_path.parent.mkdir(parents=True, exist_ok=True)
assert 1 <= len(text) <= 160
assert text.strip()
output_path.write_text(text, encoding="utf-8")

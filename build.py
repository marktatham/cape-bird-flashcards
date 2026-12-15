"""Rebuild index.html from src/template.html and src/data.json."""
import json, pathlib
root = pathlib.Path(__file__).parent
data = json.loads((root / "src/data.json").read_text(encoding="utf-8"))
tpl = (root / "src/template.html").read_text(encoding="utf-8")
(root / "index.html").write_text(tpl.replace("__DATA__", json.dumps(data, ensure_ascii=False)), encoding="utf-8")
print(f"Built index.html with {len(data)} species")

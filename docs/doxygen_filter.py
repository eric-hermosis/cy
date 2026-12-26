"""Put the title first for Doxygen while keeping Markdown breadcrumbs on GitHub."""

import sys
from pathlib import Path

text = Path(sys.argv[1]).read_text(encoding="utf-8")
breadcrumb, _, rest = text.partition("\n\n")
if breadcrumb.startswith("[Cy documentation]") and rest.startswith("# "):
    title, _, body = rest.partition("\n")
    text = f"{title}\n\n{breadcrumb}\n{body}"
sys.stdout.buffer.write(text.encode("utf-8"))

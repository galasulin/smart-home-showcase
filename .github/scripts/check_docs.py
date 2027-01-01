"""Check the README files and pages of this repository (run: python .github/scripts/check_docs.py).

Every local link and image must exist, and every README image needs a description. No network access.
"""
import html, os, re, subprocess, sys
from urllib.parse import unquote

files = subprocess.run(["git", "-c", "core.quotepath=off", "ls-files"], capture_output=True, text=True, encoding="utf-8", check=True).stdout.splitlines()
known = set(files) | {os.path.dirname(f) for f in files}
for d in list(known):
    while d:
        d = os.path.dirname(d); known.add(d)
bad = []
pages = [f for f in files if re.fullmatch(r"README(\.\w+)?\.md|(docs/|demo/)?index\.html", f)]
for page in pages:
    text = open(page, encoding="utf-8").read()
    if page.endswith(".html"):
        text = re.sub(r"<script\b[^>]*>.*?</script>", "", text, flags=re.S)
    else:
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        bad += [f"{page}: image without a description: {m.group(0)[:90]}" for m in re.finditer(r"<img(?![^>]*\balt=\"[^\"]+\")[^>]*>|!\[\]\([^)]*\)", text)]
    for link in re.findall(r"(?:\]\(|\b(?:src|href|poster)=\")([^)\"\s]+)", text):
        link = unquote(html.unescape(link)).split("#")[0].split("?")[0]
        if not link or re.match(r"[a-z][a-z0-9+.-]*:|//|/", link, re.I) or "{" in link or "$" in link:
            continue
        target = os.path.normpath(os.path.join(os.path.dirname(page), link)).replace("\\", "/")
        if target != "." and target not in known:
            bad.append(f"{page}: missing file: {link}")
print("\n".join(bad) or f"OK: {len(pages)} files checked")
sys.exit(bool(bad))

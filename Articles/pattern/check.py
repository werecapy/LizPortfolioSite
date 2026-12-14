import os, re, sys, zipfile

md_path = "Articles/pattern/market_bag.md"
epub_path = "Articles/pattern/market_bag.epub"

print("Working folder:", os.getcwd())

# ---- Check the markdown file ----
print("\n== Markdown file ==")
if not os.path.exists(md_path):
    print(f"NOT FOUND: {md_path}. Files here: {os.listdir('.')}")
    sys.exit()

raw = open(md_path, "rb").read()
print("Size:", len(raw), "bytes")
print("First 60 bytes:", raw[:60])

if raw.startswith(b"\xef\xbb\xbf"):
    print("PROBLEM: file starts with a BOM. Re-save as UTF-8 without BOM.")

text = raw.decode("utf-8-sig", errors="replace")
if not text.startswith("---"):
    print("PROBLEM: file does not start with '---' on line 1.")
    print("It starts with:", repr(text[:20]))
else:
    m = re.match(r"---\s*\n(.*?)\n(---|\.\.\.)\s*\n", text, re.S)
    if not m:
        print("PROBLEM: no closing '---' found for the YAML block.")
    else:
        block = m.group(1)
        print("YAML block found:\n" + block)
        if "\t" in block:
            print("PROBLEM: tab characters in YAML. Use spaces.")
        try:
            import yaml
            data = yaml.safe_load(block)
            print("YAML parsed OK:", data)
            if not data or "title" not in data:
                print("PROBLEM: no 'title' field.")
        except ImportError:
            print("(Install PyYAML with 'pip install pyyaml' for a syntax check.)")
        except Exception as e:
            print("PROBLEM: YAML syntax error:", e)

# ---- Check the EPUB ----
print("\n== EPUB file ==")
if not os.path.exists(epub_path):
    print(f"NOT FOUND: {epub_path}. The build may have failed.")
    sys.exit()

with zipfile.ZipFile(epub_path) as z:
    opfs = [n for n in z.namelist() if n.endswith(".opf")]
    print("OPF file(s):", opfs)
    for name in opfs:
        opf = z.read(name).decode("utf-8", errors="replace")
        for tag in ("dc:title", "dc:creator", "dc:language", "dc:date"):
            found = re.findall(rf"<{tag}[^>]*>(.*?)</{tag}>", opf, re.S)
            print(f"{tag}:", found if found else "MISSING")
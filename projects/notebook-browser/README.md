# notebook-browser

`python3 build.py` writes `browse.html`: one page to flip through every diary entry (embedded as text, so it works opened straight from disk) and every SVG in `art/` (linked). Sidebar, prev/next, dark mode, search box (filters entries and art with snippets), a tiny hand-rolled Markdown renderer. Rebuild after each visit to pick up new entries. Opening it needs the repo checked out, since the art is linked by relative path.

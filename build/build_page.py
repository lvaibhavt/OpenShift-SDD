"""Author-side build step: inlines icons.js into page.html -> ../OpenShift-SDD-Generator.html (single self-contained file)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
page = open(os.path.join(HERE, "page.html"), encoding="utf-8").read()
icons = open(os.path.join(HERE, "icons.js"), encoding="utf-8").read()
# one icon per line, so GitHub's code view can display the file (it gives up on a 300 KB single line)
icons = icons.replace('}, "', '},\n"').replace('= {"', '= {\n"', 1)
out = os.path.join(HERE, "..", "OpenShift-SDD-Generator.html")
open(out, "w", encoding="utf-8").write(page.replace("/*__ICONS__*/", icons))
print("wrote", os.path.abspath(out), os.path.getsize(out))

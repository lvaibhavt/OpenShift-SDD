"""Author-side build step: inlines icons.js into page.html -> ../OpenShift-SDD-Generator.html (single self-contained file)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
page = open(os.path.join(HERE, "page.html"), encoding="utf-8").read()
icons = open(os.path.join(HERE, "icons.js"), encoding="utf-8").read()
out = os.path.join(HERE, "..", "OpenShift-SDD-Generator.html")
open(out, "w", encoding="utf-8").write(page.replace("/*__ICONS__*/", icons))
print("wrote", os.path.abspath(out), os.path.getsize(out))

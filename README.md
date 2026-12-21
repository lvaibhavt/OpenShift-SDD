# OpenShift on OCI – SDD generator

`OpenShift-SDD-Generator.html` is a single, self-contained web page that builds a Solution Definition Document (SDD) for Red Hat OpenShift on OCI, with diagrams drawn from the Oracle OCI architecture toolkit icons.

## How to use it

GitHub only shows the page's source code; it does not run it. To use it:

1. Open `OpenShift-SDD-Generator.html` above and click **Download raw file**.
2. Open the downloaded file in Microsoft Edge or Google Chrome (double-click it). No server or install is needed.
3. Fill in the form, click **Preview SDD** to check it, then **Generate SDD**.
4. The first time, choose the folder the SDD is saved into. Each SDD gets its own subfolder with the Markdown, an HTML copy, the diagrams (`images/`) and the inputs.

## Build files

`build/` holds the author-side sources: `page.html` (the page), `icons.js` (toolkit icons exported to SVG by `export_icons.py`), and `build_page.py`, which combines them into the single HTML file.

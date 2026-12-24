# OpenShift on OCI – SDD generator

`OpenShift-SDD-Generator.html` is a single, self-contained web page that builds a Solution Definition Document (SDD) for Red Hat OpenShift on OCI, with diagrams drawn from the Oracle OCI architecture toolkit icons.

## How to use it

**Open it here:** https://lvaibhavt.github.io/OpenShift-SDD/OpenShift-SDD-Generator.html (use Microsoft Edge or Google Chrome).

Or download `OpenShift-SDD-Generator.html` (**Download raw file**) and double-click it; no server or install is needed.

1. Fill in the form, click **Preview SDD** to check it, then **Generate SDD**.
2. The first time, choose the folder the SDD is saved into. Each SDD gets its own subfolder with the Markdown, an HTML copy, the diagrams (`images/`) and the inputs.

## Build files

`build/` holds the author-side sources: `page.html` (the page), `icons.js` (toolkit icons exported to SVG by `export_icons.py`), and `build_page.py`, which combines them into the single HTML file.

## Example SDD (version 5)

[OpenShift Solution Definition Document, version 5](version-5/OpenShift-Solution-Definition-Document-v5.md) is a condensed SDD for an example customer, ABC Company, migrating OpenShift from on-premises to OCI. Under **OpenShift Installation Options**, click an installer to show or hide its animated workflow.

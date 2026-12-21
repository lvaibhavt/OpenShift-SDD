"""Build-time helper (run once by the author, not by page users):
exports the Oracle OCI toolkit icons used by the SDD page to SVG, and writes icons.js."""
import base64, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, r"C:\Claude\OCI\OCI architectural diagrams\oci-architecture-diagrams\oci-architecture-diagrams\scripts")
import ocidraw
from ocidraw import Diagram

ICONS = {
    "vm": "virtual machine", "bm": "oci compute", "gpu": "virtual machine gpu", "lb": "load balancer",
    "dns": "dns", "block": "block storage", "fss": "file storage", "obj": "oci object storage",
    "igw": "internet gateway", "nat": "nat gateway", "sgw": "service gateway", "drg": "drg",
    "cpe": "cpe", "users": "user group", "registry": "oci container registry", "vault": "vault",
    "cloudguard": "cloud guard", "logging": "logging", "monitoring": "monitoring",
    # generic icons for the on-premises current state
    "dc": "on-premises data center", "vmg": "virtual machine (generic use)", "switch": "network switch",
    "firewall": "firewall", "localstore": "local storage", "pv": "persistent volume", "container": "container",
    "containers": "multiple containers", "backup": "back up/ restore", "ad": "active directory",
    "database": "database", "privcloud": "private cloud", "users2": "user",
}
BADGES = ["vcn", "subnet", "fastconnect", "vpn", "rpc"]

drawio = ocidraw._drawio_bin()
tmp = os.path.join(HERE, "tmp"); os.makedirs(tmp, exist_ok=True)
out = {}
import re


def clean(s):
    s = s[s.index("<svg "):]
    s = re.sub(r"style=\"background:[^\"]*\"", "", s, count=1)
    s = re.sub(r"<rect fill=\"#FFFFFF\" width=\"100%\"[^>]*/>", "", s, count=1)
    s = re.sub(r"<switch>.*?</switch>", "", s, flags=re.S)
    m = re.search(r"<rect x=\"([\d.]+)\" y=\"([\d.]+)\" width=\"([\d.]+)\" height=\"([\d.]+)\" fill=\"none\" stroke=\"none\"", s)
    if m:
        x, y, w, h = m.groups()
    else:
        m = re.search(r"<image (?:x=\"([\d.]+)\" y=\"([\d.]+)\" )?width=\"([\d.]+)\" height=\"([\d.]+)\"", s)
        if not m:
            x, y, w, h = "4", "0", "60", "60"
        else:
            x, y, w, h = (m.group(1) or "0"), (m.group(2) or "0"), m.group(3), m.group(4)
    s = re.sub(r"width=\"[\d.]+px\" height=\"[\d.]+px\" viewBox=\"[^\"]*\"",
               f"width=\"{w}\" height=\"{h}\" viewBox=\"{x} {y} {w} {h}\"", s, count=1)
    return s


def export(key, build):
    d = Diagram(title=key)
    w, h = build(d)
    src = os.path.join(tmp, key + ".drawio"); svg = os.path.join(tmp, key + ".svg")
    d.save(src)
    subprocess.run([drawio, "-x", "-f", "svg", "-b", "0", "-o", svg, src, "--no-sandbox", "--disable-gpu"],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    s = clean(open(svg, encoding="utf-8").read())
    out[key] = {"w": w, "h": h, "src": "data:image/svg+xml;base64," + base64.b64encode(s.encode()).decode()}
    print("ok", key)


for k, name in ICONS.items():
    def b(d, name=name):
        n = d.icon(name, 30, 30, size=60)
        return 60, 60
    export(k, b)

for k in BADGES:
    imgs = Diagram(title="x").badges.get(k, [])
    for i, (st, bw, bh) in enumerate(imgs):
        def b(d, st=st, bw=bw, bh=bh):
            d._vertex(d._id(), "", st, 0, 0, bw, bh, d._pid(None))
            return bw, bh
        export(f"{k}{i}" if len(imgs) > 1 else k, b)

js = "// Oracle OCI Architecture Diagram Toolkit icons, exported to SVG.\nconst OCI_ICONS = " + json.dumps(out) + ";\n"
open(os.path.join(HERE, "icons.js"), "w", encoding="utf-8").write(js)
print("wrote icons.js", len(js))



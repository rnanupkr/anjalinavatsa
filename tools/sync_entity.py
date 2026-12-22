#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply tools/entity.py to the hand-written pages. Safe to run repeatedly.

* replaces every page's Person JSON-LD node with the canonical one (adds it where missing)
* types about.html as a ProfilePage whose mainEntity is the Person
* points Book authors and venture founders at the Person @id
* adds the no-JS `js` class flag to <head>, the Biography footer link, and bumps asset versions
"""
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import entity as E  # noqa: E402
import site_chrome as chrome  # noqa: E402

GENERATED = {"fashion-qa.html", "biography.html"}
LD_RE = re.compile(r'(<script type="application/ld\+json">\n)(.*?)(\n\s*</script>)', re.S)


def profile_page(old):
    return {
        "@type": "ProfilePage",
        "@id": E.PROFILE_ID,
        "url": E.SITE + "/about.html",
        "name": "About Anjalina Vatsa",
        "description": old.get("description", E.DESCRIPTION),
        "inLanguage": "en-IN",
        "dateModified": "2026-12-22",
        "isPartOf": {"@id": E.WEBSITE_ID},
        "primaryImageOfPage": {"@type": "ImageObject", "url": E.person_image()},
        "mainEntity": {"@id": E.PERSON_ID},
        "about": {"@id": E.PERSON_ID},
        "relatedLink": E.BIO_URL,
        "breadcrumb": old.get("breadcrumb", {"@id": E.SITE + "/about.html#breadcrumb"}),
    }


def fix_graph(name, graph):
    ventures = {v["@id"]: v for v in E.venture_nodes()}
    out = []
    for node in graph:
        t, nid = node.get("@type"), node.get("@id", "")
        if t == "Person":
            continue
        if name == "about.html" and t in ("AboutPage", "ProfilePage"):
            node = profile_page(node)
        if t == "Book":
            node["author"] = {"@id": E.PERSON_ID}
        if nid in ventures:
            node.update(ventures[nid])
        out.append(node)
    pos = next((i + 1 for i, n in enumerate(out) if n.get("@type") == "WebSite"), 0)
    out.insert(pos, E.person_node())
    return out


def fix_ld(name, s):
    def repl(m):
        data = json.loads(m.group(2))
        if "@graph" in data:
            data["@graph"] = fix_graph(name, data["@graph"])
        return m.group(1) + json.dumps(data, ensure_ascii=False, indent=2) + m.group(3)
    return LD_RE.sub(repl, s, count=1)


def main():
    os.chdir(E.ROOT)
    for name in sorted(glob.glob("*.html")):
        if name in GENERATED:
            continue
        s = original = open(name, encoding="utf-8").read()
        if name != "404.html":
            s = fix_ld(name, s)
        if chrome.JS_FLAG not in s:
            s = re.sub(r'(<meta name="viewport"[^>]*>\n)', r"\1  " + chrome.JS_FLAG + "\n", s, count=1)
        pre = "/" if name == "404.html" else ""
        if 'biography.html">Biography</a>' not in s:
            s = s.replace('<a href="%sabout.html">About</a><a href="%sventures.html">' % (pre, pre),
                          '<a href="%sabout.html">About</a><a href="%sbiography.html">Biography</a><a href="%sventures.html">' % (pre, pre, pre))
        s = re.sub(r'(styles\.css|products\.js|app\.js)\?v=\d+', r"\1?v=" + chrome.VERSION, s)
        if s != original:
            open(name, "w", encoding="utf-8").write(s)
            print("updated", name)


if __name__ == "__main__":
    main()

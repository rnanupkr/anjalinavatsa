#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate fashion-qa.html from tools/qa_content.py.

Usage (from the repo root):   python3 tools/build_fashion_qa.py
"""
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import entity as E  # noqa: E402
import qa_content as C  # noqa: E402
import site_chrome as chrome  # noqa: E402

SITE = "https://anjalinavatsa.com"
URL = SITE + "/fashion-qa.html"
OG_IMG = chrome.OG_IMG


def plain(paragraphs):
    text = " ".join(re.sub(r"<[^>]+>", "", p) for p in paragraphs)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def attr(s):
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- JSON-LD
def build_schema():
    faq = []
    for sec in C.SECTIONS:
        for it in sec["items"]:
            q = {
                "@type": "Question",
                "name": html.unescape(re.sub(r"<[^>]+>", "", it["q"])),
                "acceptedAnswer": {"@type": "Answer", "text": plain(it["a"])},
            }
            if it.get("lang"):
                q["inLanguage"] = it["lang"]
                q["acceptedAnswer"]["inLanguage"] = it["lang"]
            faq.append(q)

    graph = [
        {
            "@type": "WebSite",
            "@id": SITE + "/#website",
            "url": SITE + "/",
            "name": "Anjalina Vatsa",
            "inLanguage": "en-IN",
        },
        E.person_node(),
        {
            "@type": ["WebPage", "FAQPage"],
            "@id": URL + "#webpage",
            "url": URL,
            "name": C.PAGE["title_plain"],
            "headline": "Fashion Q&A: Myths Busted & Style Answers",
            "description": C.PAGE["description"],
            "inLanguage": "en-IN",
            "datePublished": C.PAGE["published"],
            "dateModified": C.PAGE["modified"],
            "isPartOf": {"@id": SITE + "/#website"},
            "author": {"@id": SITE + "/#person"},
            "about": [
                {"@type": "Thing", "name": "Fashion"},
                {"@type": "Thing", "name": "Personal style"},
                {"@type": "Thing", "name": "Fashion trends"},
                {"@type": "Thing", "name": "Fashion myths"},
            ],
            "primaryImageOfPage": {"@type": "ImageObject", "url": OG_IMG, "width": 1200, "height": 630},
            "breadcrumb": {"@id": URL + "#breadcrumb"},
            "mainEntity": faq,
        },
        {
            "@type": "BreadcrumbList",
            "@id": URL + "#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Fashion Q&A", "item": URL},
            ],
        },
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


# ---------------------------------------------------------------- HTML bits
def render_item(it):
    lang = ' lang="%s"' % it["lang"] if it.get("lang") else ""
    cls = "qa-item is-myth" if it.get("myth") else "qa-item"
    out = ['<article class="%s" id="%s"%s>' % (cls, it["id"], lang)]
    if it.get("myth"):
        out.append('  <p class="qa-myth"><span>%s</span><s>%s</s></p>' % ("मिथक" if it.get("lang") == "hi" else "Myth", it["myth"]))
    out.append('  <h3>%s</h3>' % it["q"])
    out.append('  <a class="qa-permalink" href="#%s" aria-label="Link to this answer">#</a>' % it["id"])
    out.append('  <div class="qa-answer">')
    for i, p in enumerate(it["a"]):
        out.append('    <p%s>%s</p>' % (' class="qa-lead"' if i == 0 else "", p))
    if it.get("src"):
        links = " · ".join('<a href="%s" target="_blank" rel="noopener">%s</a>' % (u, html.escape(l)) for l, u in it["src"])
        out.append('    <p class="qa-source">Source: %s</p>' % links)
    out.append("  </div>")
    out.append("</article>")
    return "\n".join(out)


def render_section(n, sec, bg):
    lang = ' lang="%s"' % sec["lang"] if sec.get("lang") else ""
    items = "\n".join(render_item(i) for i in sec["items"])
    return """
    <section class="%s qa-section" id="%s"%s aria-labelledby="%s-h">
      <div class="qa-wrap">
        <div class="head reveal">
          <p class="eyebrow">%02d / %s</p>
          <h2 id="%s-h">%s</h2>
          <p>%s</p>
        </div>
%s
      </div>
    </section>
""" % (bg, sec["id"], lang, sec["id"], n, sec["short"], sec["id"], sec["title"], sec["intro"], items)


QUOTE = """
    <section class="quote-band compact">
      <blockquote class="reveal">%s</blockquote>
      <cite class="reveal">The Anjalina Vatsa Philosophy</cite>
    </section>
"""

def main():
    total = sum(len(s["items"]) for s in C.SECTIONS)
    myths = sum(1 for s in C.SECTIONS for i in s["items"] if i.get("myth"))

    extra = (
        '  <meta property="article:published_time" content="%s" />\n'
        '  <meta property="article:modified_time" content="%s" />\n'
        '  <meta property="article:author" content="Anjalina Vatsa" />\n'
    ) % (C.PAGE["published"], C.PAGE["modified"])
    head = chrome.head(C.PAGE["title"], attr(C.PAGE["description"]), URL, build_schema(),
                       og_type="article", extra_meta=extra, devanagari=True)

    toc = "\n".join(
        '          <li><a href="#%s"%s><span>%s</span><small>%d Q&amp;A</small></a></li>'
        % (s["id"], ' lang="%s"' % s["lang"] if s.get("lang") else "", s["short"], len(s["items"]))
        for s in C.SECTIONS
    )
    takeaways = "\n".join("            <li>%s</li>" % t for t in C.TAKEAWAYS)
    chips = "\n".join('          <a href="%s">%s</a>' % (h, l) for l, h in C.RELATED)

    hero = """
  <main id="top">
    <!-- ============ PAGE HERO ============ -->
    <section class="page-hero">
      <div class="wrap">
        <div>
          <nav class="crumbs reveal" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><span>Fashion Q&amp;A</span></nav>
          <p class="eyebrow reveal">Fashion Q&amp;A</p>
          <h1 class="reveal">Fashion myths, <em>busted.</em></h1>
          <p class="reveal">What is fashion? What does it really mean to look pretty? Why do trends matter? Anjalina Vatsa answers %d of the questions people search for most, busts %d common fashion myths and decodes what is trending in 2026.</p>
        </div>
        <img class="emblem reveal" src="assets/av-logo.jpg" alt="Anjalina Vatsa emblem" width="340" height="340" />
      </div>
    </section>

    <!-- ============ KEY TAKEAWAYS + TOPIC INDEX ============ -->
    <section class="bg-1 qa-intro">
      <div class="qa-wrap">
        <div class="qa-takeaways reveal">
          <p class="eyebrow">The short answers</p>
          <h2>Fashion, style &amp; looking good <em>in five lines</em></h2>
          <ul>
%s
          </ul>
          <p class="qa-byline">By <a href="about.html">Anjalina Vatsa</a> — author, creative director, fashion entrepreneur, model and actor. Last updated <time datetime="%s">21 December 2026</time>.</p>
        </div>

        <nav class="qa-index reveal" aria-label="Fashion Q&amp;A topics">
          <p class="eyebrow">Jump to a topic</p>
          <ol class="qa-toc">
%s
          </ol>
        </nav>
      </div>
    </section>
""" % (total, myths, takeaways, C.PAGE["modified"], toc)

    body = []
    quote_after = {
        1: "Fashion is the first sentence of your story. <em>Make it unforgettable.</em>",
        4: "Style is an art. <em>Identity is everything.</em>",
    }
    for idx, sec in enumerate(C.SECTIONS):
        bg = "bg-glow" if idx % 2 == 0 else "bg-2"
        body.append(render_section(idx + 1, sec, bg))
        if idx in quote_after:
            body.append(QUOTE % quote_after[idx])

    related = """
    <!-- ============ RELATED SEARCHES ============ -->
    <section class="bg-1 qa-related">
      <div class="qa-wrap">
        <div class="head reveal">
          <p class="eyebrow">Keep exploring</p>
          <h2>People also <em>ask &amp; search</em></h2>
          <p>Jump straight to the answers readers look for most, or explore the studio, books and portfolio behind the answers.</p>
        </div>
        <div class="qa-chips reveal">
%s
        </div>
      </div>
    </section>

    <!-- ============ CTA ============ -->
    <section class="cta-band">
      <div class="wrap-narrow">
        <p class="eyebrow reveal">Ask Anjalina</p>
        <h2 class="reveal">Still have a fashion <em>question?</em></h2>
        <p class="reveal">Styling doubts, occasion dressing, modelling or acting, or a collaboration idea? Send your question to the studio, and it might become the next answer on this page.</p>
        <div class="actions reveal">
          <a class="btn btn-gold" href="contact.html">Ask a Question</a>
          <a class="btn btn-line" href="fashion-studio.html">Shop the Studio</a>
        </div>
      </div>
    </section>
  </main>
""" % chips

    out = head + chrome.header("fashion-qa.html") + hero + "".join(body) + related + chrome.footer()
    path = os.path.join(ROOT, "fashion-qa.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(out)
    print("Wrote %s  (%d questions, %d myths)" % (path, total, myths))


if __name__ == "__main__":
    main()

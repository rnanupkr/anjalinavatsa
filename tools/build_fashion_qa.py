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

import qa_content as C  # noqa: E402

SITE = "https://anjalinavatsa.com"
URL = SITE + "/fashion-qa.html"
OG_IMG = SITE + "/assets/og-image.jpg"
VERSION = "20261221"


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
        {
            "@type": "Person",
            "@id": SITE + "/#person",
            "name": "Anjalina Vatsa",
            "alternateName": "Anjali",
            "url": SITE + "/",
            "image": SITE + "/assets/av-logo.jpg",
            "jobTitle": ["Author", "Creative Director", "Fashion Entrepreneur", "Model", "Actor"],
            "sameAs": ["https://www.instagram.com/anjalinavatsa/"],
        },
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

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{url}" />
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />
  <meta name="author" content="Anjalina Vatsa" />
  <meta name="theme-color" content="#0f0e0c" />
  <meta property="og:site_name" content="Anjalina Vatsa" />
  <meta property="og:locale" content="en_IN" />
  <meta property="og:type" content="article" />
  <meta property="og:url" content="{url}" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:image" content="{og}" />
  <meta property="og:image:secure_url" content="{og}" />
  <meta property="og:image:type" content="image/jpeg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="Anjalina Vatsa — Style is an art. Identity is everything." />
  <meta property="article:published_time" content="{pub}" />
  <meta property="article:modified_time" content="{mod}" />
  <meta property="article:author" content="Anjalina Vatsa" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{title}" />
  <meta name="twitter:description" content="{desc}" />
  <meta name="twitter:image" content="{og}" />
  <meta name="twitter:image:alt" content="Anjalina Vatsa — Style is an art. Identity is everything." />
  <link rel="icon" type="image/png" href="/assets/favicon.png" />
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Manrope:wght@300;400;500;600;700&family=Noto+Sans+Devanagari:wght@400;500;600&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="css/styles.css?v={ver}" />
  <script type="application/ld+json">
{schema}
  </script>
</head>
"""

HEADER = """<body>

  <!-- ============ HEADER ============ -->
  <header class="site-header" id="siteHeader">
    <div class="nav">
      <a class="brandmark" href="/" aria-label="Anjalina Vatsa — home">
        <img src="assets/av-logo-sm.jpg" alt="Anjalina Vatsa emblem" width="50" height="50" />
        <span class="brandname">ANJALINA VATSA<small>THE OFFICIAL WORLD</small></span>
      </a>
      <nav id="mainNav" aria-label="Main">
        <a href="/">Home</a>
        <a href="about.html">About</a>
        <a href="ventures.html">Ventures</a>
        <a href="fashion-studio.html">Fashion Studio</a>
        <a href="portfolio.html">Portfolio</a>
        <a href="books.html">Books</a>
        <a href="fashion-qa.html" class="active" aria-current="page">Fashion Q&amp;A</a>
        <a href="contact.html">Contact</a>
      </nav>
      <div class="nav-actions">
        <button class="bag-btn" id="openBag" type="button" aria-label="Open enquiry bag">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M6 7h12l1 13H5L6 7Z"/><path d="M9 7a3 3 0 0 1 6 0"/></svg>
          <span>Bag</span><b id="bagCount">0</b>
        </button>
        <a class="btn btn-gold btn-sm collab" href="contact.html">Collaborate</a>
        <button class="menu-btn" id="menuBtn" type="button" aria-label="Toggle menu" aria-expanded="false" aria-controls="mainNav">
          <span></span><span></span><span></span>
        </button>
      </div>
    </div>
  </header>
"""

FOOTER = """
  <!-- ============ FOOTER ============ -->
  <footer class="site-footer">
    <div class="wrap footer-grid">
      <div class="footer-brand">
        <img class="emblem" src="assets/av-logo-sm.jpg" alt="Anjalina Vatsa emblem" width="96" height="96" loading="lazy" />
        <p>Style is an art. Identity is everything.</p>
      </div>
      <div class="footer-col">
        <h4>Explore</h4>
        <div class="footer-links"><a href="/">Home</a><a href="about.html">About</a><a href="ventures.html">Ventures</a><a href="fashion-studio.html">Fashion Studio</a></div>
      </div>
      <div class="footer-col">
        <h4>Discover</h4>
        <div class="footer-links"><a href="portfolio.html">Portfolio</a><a href="books.html">Books</a><a href="fashion-qa.html">Fashion Q&amp;A</a><a href="contact.html">Contact</a></div>
      </div>
      <div class="footer-col">
        <h4>Connect</h4>
        <div class="footer-links">
          <a href="https://wa.me/919136475015" target="_blank" rel="noopener">WhatsApp</a>
          <a href="https://www.instagram.com/anjalinavatsa/" target="_blank" rel="noopener">Instagram</a>
          <a href="#top" id="toTop">Back to top ↑</a>
        </div>
      </div>
    </div>
    <div class="copyright">© <span id="year"></span> ANJALINA VATSA. ALL RIGHTS RESERVED. &nbsp;·&nbsp; FASHION · ENTERTAINMENT · CREATIVITY · LIFESTYLE</div>
  </footer>

  <a class="wa-float" href="https://wa.me/919136475015" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">
    <svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 11.5a8.5 8.5 0 0 1-12.6 7.4L3 20.5l1.7-5.2A8.5 8.5 0 1 1 21 11.5Z"/><path d="M9 8.5c0 3.5 3 6.5 6.5 6.5l1-1.5-2-1-.9.9a4 4 0 0 1-2-2l.9-.9-1-2L9 8.5Z"/></svg>
  </a>

  <script src="js/products.js?v={ver}"></script>
  <script src="js/app.js?v={ver}"></script>
</body>
</html>
"""


def main():
    total = sum(len(s["items"]) for s in C.SECTIONS)
    myths = sum(1 for s in C.SECTIONS for i in s["items"] if i.get("myth"))

    head = HEAD.format(
        title=C.PAGE["title"], desc=attr(C.PAGE["description"]), url=URL, og=OG_IMG,
        pub=C.PAGE["published"], mod=C.PAGE["modified"], ver=VERSION, schema=build_schema(),
    )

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

    out = head + HEADER + hero + "".join(body) + related + FOOTER.replace("{ver}", VERSION)
    path = os.path.join(ROOT, "fashion-qa.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(out)
    print("Wrote %s  (%d questions, %d myths)" % (path, total, myths))


if __name__ == "__main__":
    main()

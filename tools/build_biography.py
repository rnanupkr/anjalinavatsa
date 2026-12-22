#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate biography.html and llms.txt from tools/entity.py.

Usage (from the repo root):   python3 tools/build_biography.py
"""
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import entity as E  # noqa: E402
import site_chrome as chrome  # noqa: E402

URL = E.BIO_URL
MODIFIED = "2026-12-22"
MODIFIED_LABEL = "22 December 2026"
TITLE = "Who Is Anjalina Vatsa? Biography, Career &amp; Books"
TITLE_PLAIN = "Who Is Anjalina Vatsa? Biography, Career & Books"
H1_SUB = "Biography, Career, Books, Fashion and Creative Ventures"

INSTAGRAM = dict(E.SAME_AS).get("Instagram")


def plain(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def L(href, text):
    return '<a href="%s">%s</a>' % (href, text)


FAQ = [
    ("Who is Anjalina Vatsa?",
     E.DESCRIPTION + " She works across fashion, entertainment, publishing and creative direction."),
    ("Is Anjali the same person as Anjalina Vatsa?",
     "Yes. Anjalina Vatsa is also known as Anjali, and her books carry the author credit “Anjalina Vatsa (Anjali)”."),
    ("What is Anjalina Vatsa known for?",
     "She is known for her work as an author, creative director, fashion entrepreneur, model and actor, and for her ventures "
     "Anjalina Vatsa Fashion Studio, Anjalina Vatsa Productions and the Modelling Academy."),
    ("What books has Anjalina Vatsa written?",
     "Her books include <em>Good Citizens: The Lost Art of Learning</em> (English), <em lang=\"hi\">पेड़ के नीचे आसमान</em> (Hindi) "
     "and <em lang=\"hi\">फैशन की नई सोच: अभिषेक वशिष्ठ</em> (Hindi). See the " + L("books.html", "Books page") + "."),
    ("Where is Anjalina Vatsa based?",
     "She is based in the Mumbai Metropolitan Region, Maharashtra, India."),
    ("What is Anjalina Vatsa Fashion Studio?",
     E.VENTURES[0]["description"] + " Visit the " + L("fashion-studio.html", "Fashion Studio") + "."),
    ("What is Anjalina Vatsa Productions?",
     E.VENTURES[1]["description"]),
    ("What is the Modelling Academy?",
     E.VENTURES[2]["description"] + " " + L("contact.html?interest=Modelling%20%2F%20Acting", "Register your interest") + "."),
    ("What is Anjalina Vatsa’s official website and Instagram?",
     "Her official website is " + L(E.SITE + "/", "anjalinavatsa.com") + " and her official Instagram is "
     + L(INSTAGRAM, "@anjalinavatsa") + "."),
    ("How can I contact Anjalina Vatsa for collaborations or media?",
     "Use the " + L("contact.html", "contact page") + " for fashion orders, brand collaborations, modelling and acting assignments, "
     "events and media, or message the studio on WhatsApp at +91 91364 75015."),
]


# ---------------------------------------------------------------- JSON-LD
def schema():
    books = []
    for b in E.BOOKS:
        node = E.book_ref(b)
        node["description"] = b["about"]
        books.append(node)
    graph = [
        {"@type": "WebSite", "@id": E.WEBSITE_ID, "url": E.SITE + "/", "name": "Anjalina Vatsa", "inLanguage": "en-IN"},
        E.person_node(),
        {
            "@type": "Organization",
            "@id": E.ORG_ID,
            "name": "Anjalina Vatsa",
            "url": E.SITE + "/",
            "logo": {"@type": "ImageObject", "url": E.SITE + "/assets/av-logo.jpg", "width": 720, "height": 720},
            "founder": {"@id": E.PERSON_ID},
            "sameAs": [u for _, u in E.SAME_AS],
            "subOrganization": [{"@id": v["id"]} for v in E.VENTURES],
        },
        *E.venture_nodes(),
        *books,
        {
            "@type": "WebPage",
            "@id": URL + "#webpage",
            "url": URL,
            "name": TITLE_PLAIN,
            "headline": "Who Is Anjalina Vatsa? " + H1_SUB,
            "description": E.DESCRIPTION,
            "inLanguage": "en-IN",
            "dateModified": MODIFIED,
            "isPartOf": {"@id": E.WEBSITE_ID},
            "about": {"@id": E.PERSON_ID},
            "mainEntity": {"@id": E.PERSON_ID},
            "publisher": {"@id": E.ORG_ID},
            "primaryImageOfPage": {"@type": "ImageObject", "url": E.person_image()},
            "breadcrumb": {"@id": URL + "#breadcrumb"},
            "hasPart": {"@id": URL + "#faq"},
        },
        {
            "@type": "FAQPage",
            "@id": URL + "#faq",
            "isPartOf": {"@id": URL + "#webpage"},
            "about": {"@id": E.PERSON_ID},
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
                for q, a in FAQ
            ],
        },
        {
            "@type": "BreadcrumbList",
            "@id": URL + "#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": E.SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "About", "item": E.SITE + "/about.html"},
                {"@type": "ListItem", "position": 3, "name": "Biography", "item": URL},
            ],
        },
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


# ---------------------------------------------------------------- HTML
def source_link(url):
    return ' <a class="bio-src" href="%s" target="_blank" rel="noopener">[source]</a>' % html.escape(url, quote=True)


def dated_list(section_id, eyebrow, title, intro, rows, fmt):
    if not rows:
        return ""
    items = "\n".join("          <li><b>%s</b><span>%s%s</span></li>" % (
        html.escape(r.get("year", "")), fmt(r), source_link(r["source"]) if r.get("source") else "") for r in rows)
    return """
    <section class="bg-2 qa-section" id="%s">
      <div class="qa-wrap">
        <div class="head reveal"><p class="eyebrow">%s</p><h2>%s</h2><p>%s</p></div>
        <ol class="bio-timeline">
%s
        </ol>
      </div>
    </section>
""" % (section_id, eyebrow, title, intro, items)


def build_page():
    facts = [
        ("Full name", E.NAME),
        ("Also known as", ", ".join(E.ALTERNATE_NAMES)),
        ("Nationality", E.NATIONALITY),
        ("Based in", E.BASED_IN),
        ("Professions", ", ".join(E.JOB_TITLES)),
        ("Writes in", " and ".join(n for _, n in E.LANGUAGES)),
        ("Ventures", ", ".join(L(v["url"].replace(E.SITE + "/", ""), v["name"]) for v in E.VENTURES)),
        ("Books", "; ".join('<span lang="%s">%s</span>' % (b["inLanguage"], b["name"]) for b in E.BOOKS)),
        ("Official website", L(E.SITE + "/", "anjalinavatsa.com")),
        ("Official profiles", ", ".join('<a href="%s" target="_blank" rel="noopener me">%s</a>' % (u, n) for n, u in E.SAME_AS)),
    ]
    facts_html = "\n".join("          <div><dt>%s</dt><dd>%s</dd></div>" % f for f in facts)

    bio = "\n".join("          <p>%s</p>" % p for p in E.BIO_PARAGRAPHS[:2])
    ventures_ol = "\n".join("            <li><b>%s:</b> %s</li>" % (v["name"], v["description"]) for v in E.VENTURES)
    bio_rest = "\n".join("          <p>%s</p>" % p for p in E.BIO_PARAGRAPHS[2:])

    roles = [
        ("Author", "Has written books in English and Hindi on education and on the lives of remarkable people. " + L("#books", "See her books") + "."),
        ("Creative Director", "Shapes the concept, colour, styling and mood of fashion shoots, shows and campaigns."),
        ("Fashion Entrepreneur", "Leads " + L("fashion-studio.html", "Anjalina Vatsa Fashion Studio") + ", offering designer occasionwear, gowns, apparel, perfumes and accessories."),
        ("Model", "Works in runway, editorial and campaign modelling. " + L("portfolio.html", "View the portfolio") + "."),
        ("Actor", "Works on camera as an actor, alongside her modelling and production work through Anjalina Vatsa Productions."),
    ]
    roles_html = "\n".join(
        '          <article class="panel compact reveal"><p class="eyebrow">%02d</p><h3>%s</h3><p>%s</p></article>' % (i + 1, r, d)
        for i, (r, d) in enumerate(roles))

    ventures_html = "\n".join(
        '          <article class="panel compact reveal"><p class="eyebrow">Venture %02d</p><h3>%s</h3><p>%s</p><a class="textlink" href="%s">Learn more <span aria-hidden="true">→</span></a></article>'
        % (i + 1, v["name"], v["description"], v["url"].replace(E.SITE + "/", "")) for i, v in enumerate(E.VENTURES))

    def pub(b):
        bits = [x for x in (b.get("publisher"), b.get("datePublished"), ("ISBN " + b["isbn"]) if b.get("isbn") else "") if x]
        return " · ".join(html.escape(x) for x in bits)

    show_pub = any(pub(b) for b in E.BOOKS)
    book_rows = "\n".join(
        '            <tr><th scope="row"><a href="%s" lang="%s">%s</a></th><td>%s</td><td>%s</td><td>%s</td>%s</tr>'
        % (b["id"].replace(E.SITE + "/", ""), b["inLanguage"], b["name"], b["language"], b["genre"], b["about"],
           "<td>%s</td>" % pub(b) if show_pub else "") for b in E.BOOKS)

    faq_html = "\n".join(
        '        <article class="qa-item" id="faq-%d">\n          <h3>%s</h3>\n          <div class="qa-answer"><p class="qa-lead">%s</p></div>\n        </article>'
        % (i + 1, q, a) for i, (q, a) in enumerate(FAQ))

    refs = [
        (E.SITE + "/about.html", "About Anjalina Vatsa — official website"),
        (E.SITE + "/books.html", "Books by Anjalina Vatsa — official website"),
        (E.SITE + "/ventures.html", "Ventures: Fashion Studio, Productions and Modelling Academy — official website"),
        (E.SITE + "/portfolio.html", "Portfolio — official website"),
    ] + [(u, "Official %s profile" % n) for n, u in E.SAME_AS]
    for group in (E.TIMELINE, E.CREDITS, E.RECOGNITION):
        for r in group:
            if r.get("source"):
                refs.append((r["source"], r.get("event") or r.get("title") or r["source"]))
    refs_html = "\n".join('          <li><a href="%s"%s>%s</a></li>' % (
        u, "" if u.startswith(E.SITE) else ' target="_blank" rel="noopener"', html.escape(t)) for u, t in refs)

    hero_img = E.person_image().replace(E.SITE + "/", "")
    hero_alt = "Anjalina Vatsa — portrait" if hero_img == E.PORTRAIT else "Anjalina Vatsa emblem"

    main = """
  <main id="top">
    <!-- ============ PAGE HERO ============ -->
    <section class="page-hero bio-hero">
      <div class="wrap">
        <div>
          <nav class="crumbs reveal" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="about.html">About</a><span>/</span><span>Biography</span></nav>
          <p class="eyebrow reveal">Official biography</p>
          <h1 class="reveal">Who Is Anjalina Vatsa? <em class="h1-sub">{h1sub}</em></h1>
          <p class="reveal">{desc}</p>
        </div>
        <img class="emblem reveal" src="{img}" alt="{alt}" width="340" height="340" />
      </div>
    </section>

    <!-- ============ OFFICIAL BIOGRAPHY ============ -->
    <section class="bg-1 qa-section" id="official-biography">
      <div class="qa-wrap">
        <div class="head reveal"><p class="eyebrow">01 / Official professional biography</p><h2>Anjalina Vatsa — <em>biography</em></h2></div>
        <div class="bio-text">
{bio}
          <p>She is associated with three creative ventures:</p>
          <ol>
{ventures_ol}
          </ol>
{bio_rest}
          <p class="qa-byline">Official source: <a href="/">anjalinavatsa.com</a>. Last updated <time datetime="{mod}">{modlabel}</time>.</p>
        </div>
      </div>
    </section>

    <!-- ============ QUICK FACTS ============ -->
    <section class="bg-2 qa-section" id="quick-facts">
      <div class="qa-wrap">
        <div class="head reveal"><p class="eyebrow">02 / Quick facts</p><h2>At a <em>glance</em></h2></div>
        <dl class="bio-facts">
{facts}
        </dl>
      </div>
    </section>

    <!-- ============ CAREER ============ -->
    <section class="bg-glow qa-section" id="career">
      <div class="wrap">
        <div class="head reveal"><p class="eyebrow">03 / Career</p><h2>Professional <em>roles</em></h2><p>Anjalina Vatsa works across five connected disciplines.</p></div>
        <div class="grid-3 bio-grid">
{roles}
        </div>
      </div>
    </section>

    <!-- ============ VENTURES ============ -->
    <section class="bg-1 qa-section" id="ventures">
      <div class="wrap">
        <div class="head reveal"><p class="eyebrow">04 / Ventures</p><h2>Fashion &amp; <em>creative ventures</em></h2></div>
        <div class="grid-3 bio-grid">
{ventures}
        </div>
      </div>
    </section>

    <!-- ============ BOOKS ============ -->
    <section class="bg-2 qa-section" id="books">
      <div class="qa-wrap">
        <div class="head reveal"><p class="eyebrow">05 / Books</p><h2>Books by <em>Anjalina Vatsa</em></h2><p>Author credit on all titles: Anjalina Vatsa (Anjali).</p></div>
        <div class="bio-table-wrap">
          <table class="bio-table">
            <thead><tr><th scope="col">Title</th><th scope="col">Language</th><th scope="col">Genre</th><th scope="col">Subject</th>{pubhead}</tr></thead>
            <tbody>
{books}
            </tbody>
          </table>
        </div>
      </div>
    </section>
{timeline}{credits}{recognition}
    <!-- ============ FAQ ============ -->
    <section class="bg-glow qa-section" id="faq">
      <div class="qa-wrap">
        <div class="head reveal"><p class="eyebrow">Frequently asked</p><h2>Questions about <em>Anjalina Vatsa</em></h2></div>
{faq}
      </div>
    </section>

    <!-- ============ REFERENCES ============ -->
    <section class="bg-1 qa-section" id="references">
      <div class="qa-wrap">
        <div class="head reveal"><p class="eyebrow">Sources</p><h2>References &amp; <em>official profiles</em></h2><p>For media use, quote the official biography above and cite this page. For verification or press enquiries, <a href="contact.html">contact the team</a>.</p></div>
        <ol class="bio-refs">
{refs}
        </ol>
      </div>
    </section>
  </main>
""".format(
        h1sub=H1_SUB, desc=E.DESCRIPTION, img=hero_img, alt=hero_alt, bio=bio, ventures_ol=ventures_ol,
        bio_rest=bio_rest, mod=MODIFIED, modlabel=MODIFIED_LABEL, facts=facts_html, roles=roles_html,
        ventures=ventures_html, pubhead='<th scope="col">Publication</th>' if show_pub else "", books=book_rows,
        timeline=dated_list("timeline", "Career timeline", "Career <em>timeline</em>", "Dated milestones, each with a supporting reference.",
                            E.TIMELINE, lambda r: html.escape(r["event"])),
        credits=dated_list("credits", "Credits", "Modelling &amp; acting <em>credits</em>", "Verified credits, each with a supporting reference.",
                           E.CREDITS, lambda r: html.escape(r["title"]) + (" — " + html.escape(r["role"]) if r.get("role") else "")),
        recognition=dated_list("recognition", "Press &amp; recognition", "Interviews &amp; <em>recognition</em>", "Documented interviews, awards and recognitions.",
                               E.RECOGNITION, lambda r: html.escape(r["title"])),
        faq=faq_html, refs=refs_html,
    )

    page = (chrome.head(TITLE, html.escape(E.DESCRIPTION, quote=True), URL, schema(), og_type="profile")
            + chrome.header("about.html") + main + chrome.footer())
    with open(os.path.join(E.ROOT, "biography.html"), "w", encoding="utf-8") as f:
        f.write(page)
    print("Wrote biography.html")


def build_llms():
    lines = [
        "# Anjalina Vatsa",
        "",
        "> " + E.DESCRIPTION,
        "",
        plain(E.BIO_PARAGRAPHS[1]),
        "",
        "This file is a plain-text guide to the official website of Anjalina Vatsa. "
        "The most complete factual reference is the biography page.",
        "",
        "## Identity",
        "",
        "- Name: " + E.NAME,
        "- Also known as: " + ", ".join(E.ALTERNATE_NAMES),
        "- Nationality: " + E.NATIONALITY,
        "- Based in: " + E.BASED_IN,
        "- Professions: " + ", ".join(E.JOB_TITLES),
        "- Official website: " + E.SITE + "/",
    ] + ["- Official %s: %s" % (n, u) for n, u in E.SAME_AS] + [
        "",
        "## Key pages",
        "",
        "- [Biography](%s): Who is Anjalina Vatsa — official biography, quick facts, career, ventures, books and FAQs" % URL,
        "- [About](%s/about.html): Profile page, story and philosophy" % E.SITE,
        "- [Books](%s/books.html): Books by Anjalina Vatsa in English and Hindi" % E.SITE,
        "- [Ventures](%s/ventures.html): Anjalina Vatsa Fashion Studio, Anjalina Vatsa Productions and the Modelling Academy" % E.SITE,
        "- [Fashion Studio](%s/fashion-studio.html): Designer gowns and occasionwear, sizes XS–XL, ordering via WhatsApp" % E.SITE,
        "- [Portfolio](%s/portfolio.html): Runway, editorial, campaign and on-camera work" % E.SITE,
        "- [Fashion Q&A](%s/fashion-qa.html): Anjalina Vatsa answers common fashion questions and busts fashion myths" % E.SITE,
        "- [Contact](%s/contact.html): Orders, collaborations, modelling and acting assignments, events and media" % E.SITE,
        "",
        "## Books",
        "",
    ] + ["- %s (%s, %s)" % (b["name"], b["language"], b["genre"]) for b in E.BOOKS] + [
        "",
        "## Ventures",
        "",
    ] + ["- %s: %s" % (v["name"], v["description"]) for v in E.VENTURES] + [""]
    with open(os.path.join(E.ROOT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("Wrote llms.txt")


if __name__ == "__main__":
    build_page()
    build_llms()

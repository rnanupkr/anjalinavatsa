# -*- coding: utf-8 -*-
"""Shared <head>, header and footer for the generated pages (fashion-qa.html, biography.html)."""

VERSION = "20261222"
OG_IMG = "https://anjalinavatsa.com/assets/og-image.jpg"

# Adds the `js` class before first paint; CSS only hides `.reveal` blocks when it is present,
# so the content stays visible to visitors and crawlers that do not run JavaScript.
JS_FLAG = '<script>document.documentElement.classList.add("js")</script>'

FONTS = "family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Manrope:wght@300;400;500;600;700"

NAV = [
    ("/", "Home"),
    ("about.html", "About"),
    ("ventures.html", "Ventures"),
    ("fashion-studio.html", "Fashion Studio"),
    ("portfolio.html", "Portfolio"),
    ("books.html", "Books"),
    ("fashion-qa.html", "Fashion Q&amp;A"),
    ("contact.html", "Contact"),
]


def head(title, description, url, schema, og_type="website", extra_meta="", devanagari=False):
    fonts = FONTS + ("&family=Noto+Sans+Devanagari:wght@400;500;600" if devanagari else "")
    return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  {js}
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{url}" />
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />
  <meta name="author" content="Anjalina Vatsa" />
  <meta name="theme-color" content="#0f0e0c" />
  <meta property="og:site_name" content="Anjalina Vatsa" />
  <meta property="og:locale" content="en_IN" />
  <meta property="og:type" content="{og_type}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:image" content="{og}" />
  <meta property="og:image:secure_url" content="{og}" />
  <meta property="og:image:type" content="image/jpeg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="Anjalina Vatsa — Style is an art. Identity is everything." />
{extra}  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{title}" />
  <meta name="twitter:description" content="{desc}" />
  <meta name="twitter:image" content="{og}" />
  <meta name="twitter:image:alt" content="Anjalina Vatsa — Style is an art. Identity is everything." />
  <link rel="icon" type="image/png" href="/assets/favicon.png" />
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="css/styles.css?v={ver}" />
  <script type="application/ld+json">
{schema}
  </script>
</head>
""".format(js=JS_FLAG, title=title, desc=description, url=url, og_type=og_type, og=OG_IMG,
           extra=extra_meta, fonts=fonts, ver=VERSION, schema=schema)


def header(active):
    links = []
    for href, label in NAV:
        if href == active:
            links.append('        <a href="%s" class="active" aria-current="page">%s</a>' % (href, label))
        else:
            links.append('        <a href="%s">%s</a>' % (href, label))
    return """<body>

  <!-- ============ HEADER ============ -->
  <header class="site-header" id="siteHeader">
    <div class="nav">
      <a class="brandmark" href="/" aria-label="Anjalina Vatsa — home">
        <img src="assets/av-logo-sm.jpg" alt="Anjalina Vatsa emblem" width="50" height="50" />
        <span class="brandname">ANJALINA VATSA<small>THE OFFICIAL WORLD</small></span>
      </a>
      <nav id="mainNav" aria-label="Main">
%s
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
""" % "\n".join(links)


def footer():
    return """
  <!-- ============ FOOTER ============ -->
  <footer class="site-footer">
    <div class="wrap footer-grid">
      <div class="footer-brand">
        <img class="emblem" src="assets/av-logo-sm.jpg" alt="Anjalina Vatsa emblem" width="96" height="96" loading="lazy" />
        <p>Style is an art. Identity is everything.</p>
      </div>
      <div class="footer-col">
        <h4>Explore</h4>
        <div class="footer-links"><a href="/">Home</a><a href="about.html">About</a><a href="biography.html">Biography</a><a href="ventures.html">Ventures</a><a href="fashion-studio.html">Fashion Studio</a></div>
      </div>
      <div class="footer-col">
        <h4>Discover</h4>
        <div class="footer-links"><a href="portfolio.html">Portfolio</a><a href="books.html">Books</a><a href="fashion-qa.html">Fashion Q&amp;A</a><a href="contact.html">Contact</a></div>
      </div>
      <div class="footer-col">
        <h4>Connect</h4>
        <div class="footer-links">
          <a href="tel:+919136475015">+91 91364 75015</a>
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

  <script src="js/products.js?v=%s"></script>
  <script src="js/app.js?v=%s"></script>
</body>
</html>
""" % (VERSION, VERSION)

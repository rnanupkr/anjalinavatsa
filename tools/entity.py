# -*- coding: utf-8 -*-
"""
Single source of truth for who Anjalina Vatsa is.

Everything that describes her identity is generated from this file:
  * the Person JSON-LD on every page          (tools/sync_entity.py)
  * the ProfilePage JSON-LD on about.html     (tools/sync_entity.py)
  * biography.html                            (tools/build_biography.py)
  * llms.txt                                  (tools/build_biography.py)

After editing, run from the repo root:
    python3 tools/build_all.py

ONLY ADD FACTS THAT CAN BE VERIFIED. Every TIMELINE / CREDITS / RECOGNITION
entry should carry a `source` URL (publisher page, IMDb, news article, event
page, ISBN record...). Empty lists are simply not shown on the page.
"""
import os

SITE = "https://anjalinavatsa.com"
PERSON_ID = SITE + "/#person"
ORG_ID = SITE + "/#organization"
WEBSITE_ID = SITE + "/#website"
PROFILE_ID = SITE + "/about.html#profile"
BIO_URL = SITE + "/biography.html"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# The Person image should be a real photograph of her. Until
# assets/about-portrait.jpg is uploaded, the AV emblem is used as a fallback.
PORTRAIT = "assets/about-portrait.jpg"
FALLBACK_IMAGE = "assets/av-logo.jpg"


def person_image():
    path = PORTRAIT if os.path.exists(os.path.join(ROOT, PORTRAIT)) else FALLBACK_IMAGE
    return SITE + "/" + path


NAME = "Anjalina Vatsa"
ALTERNATE_NAMES = ["Anjali"]
NATIONALITY = "Indian"
BASED_IN = "Mumbai Metropolitan Region, Maharashtra, India"
JOB_TITLES = ["Author", "Creative Director", "Fashion Entrepreneur", "Model", "Actor"]
LANGUAGES = [("en", "English"), ("hi", "Hindi")]
KNOWS_ABOUT = [
    "Fashion",
    "Creative Direction",
    "Modelling",
    "Acting",
    "Fashion Entrepreneurship",
    "Writing and Publishing",
    "Biography Writing",
    "Education",
]

# Genuine public profiles only. Add LinkedIn, IMDb, Amazon/Goodreads author
# pages, Wikidata, YouTube, etc. here once they exist and are verified.
SAME_AS = [
    ("Instagram", "https://www.instagram.com/anjalinavatsa/"),
]

# The foundational entity description. Reuse it verbatim on profiles and in media bios.
DESCRIPTION = (
    "Anjalina Vatsa, also known as Anjali, is an Indian author, creative director, "
    "fashion entrepreneur, model and actor based in the Mumbai Metropolitan Region."
)

BIO_PARAGRAPHS = [
    DESCRIPTION,
    "She works across fashion, entertainment, publishing and creative direction, bringing together "
    "visual storytelling, fashion design and literary expression.",
    "As an author, Anjalina Vatsa has written books in English and Hindi, including "
    "<em>Good Citizens: The Lost Art of Learning</em>, <em lang=\"hi\">पेड़ के नीचे आसमान</em> and "
    "<em lang=\"hi\">फैशन की नई सोच: अभिषेक वशिष्ठ</em>.",
    "Her professional interests span fashion, creative direction, modelling, acting, literature and entrepreneurship.",
]

VENTURES = [
    {
        "id": SITE + "/#fashion-studio",
        "type": "Organization",
        "name": "Anjalina Vatsa Fashion Studio",
        "url": SITE + "/fashion-studio.html",
        "description": "A fashion venture featuring designer occasionwear, gowns, apparel, perfumes and accessories.",
    },
    {
        "id": SITE + "/#productions",
        "type": "Organization",
        "name": "Anjalina Vatsa Productions",
        "url": SITE + "/ventures.html",
        "description": "A creative production venture focused on fashion shows, modelling, acting, casting and brand collaborations.",
    },
    {
        "id": SITE + "/#modelling-academy",
        "type": "EducationalOrganization",
        "name": "Modelling Academy",
        "url": SITE + "/ventures.html#academy",
        "description": "An initiative focused on developing aspiring models through training in confidence, runway presence and professional skills.",
    },
]

# Add publisher / datePublished / isbn / numberOfPages / buy links when known —
# they are rendered on biography.html and added to the Book schema automatically.
BOOKS = [
    {
        "id": SITE + "/books.html#good-citizens",
        "name": "Good Citizens: The Lost Art of Learning",
        "inLanguage": "en",
        "language": "English",
        "genre": "Education / non-fiction",
        "about": "Restoring wisdom, character and curiosity to modern education.",
        "publisher": "",
        "datePublished": "",
        "isbn": "",
    },
    {
        "id": SITE + "/books.html#ped-ke-niche-aasmaan",
        "name": "पेड़ के नीचे आसमान",
        "inLanguage": "hi",
        "language": "Hindi",
        "genre": "Biography",
        "about": "The life and service of Gopal Krishna Bhatnagar.",
        "publisher": "",
        "datePublished": "",
        "isbn": "",
    },
    {
        "id": SITE + "/books.html#fashion-ki-nai-soch",
        "name": "फैशन की नई सोच: अभिषेक वशिष्ठ — The King of Concepts",
        "inLanguage": "hi",
        "language": "Hindi",
        "genre": "Biography / fashion",
        "about": "The creative vision of fashion personality Abhishek Vashisht, “The King of Concepts”.",
        "publisher": "",
        "datePublished": "",
        "isbn": "",
    },
]

# Career timeline — dated, verifiable milestones only. Example:
#   {"year": "2024", "event": "Published Good Citizens: The Lost Art of Learning", "source": "https://..."},
TIMELINE = []

# Verified modelling / acting / creative-direction credits. Example:
#   {"year": "2025", "title": "Show or film name", "role": "Model", "source": "https://..."},
CREDITS = []

# Interviews, press features, awards and recognitions. Example:
#   {"year": "2025", "title": "Interview in Publication X", "source": "https://..."},
RECOGNITION = []


# ----------------------------------------------------------------- JSON-LD
def book_ref(b):
    node = {
        "@type": "Book",
        "@id": b["id"],
        "name": b["name"],
        "url": b["id"],
        "inLanguage": b["inLanguage"],
        "author": {"@id": PERSON_ID},
    }
    if b.get("genre"):
        node["genre"] = b["genre"]
    if b.get("publisher"):
        node["publisher"] = {"@type": "Organization", "name": b["publisher"]}
    if b.get("datePublished"):
        node["datePublished"] = b["datePublished"]
    if b.get("isbn"):
        node["isbn"] = b["isbn"]
    return node


def person_node():
    return {
        "@type": "Person",
        "@id": PERSON_ID,
        "name": NAME,
        "alternateName": ALTERNATE_NAMES,
        "url": SITE + "/",
        "mainEntityOfPage": {"@id": PROFILE_ID},
        "image": person_image(),
        "description": DESCRIPTION,
        "jobTitle": JOB_TITLES,
        "nationality": {"@type": "Country", "name": "India"},
        "homeLocation": {
            "@type": "Place",
            "name": "Mumbai Metropolitan Region",
            "address": {"@type": "PostalAddress", "addressRegion": "Maharashtra", "addressCountry": "IN"},
        },
        "knowsAbout": KNOWS_ABOUT,
        "knowsLanguage": [code for code, _ in LANGUAGES],
        "sameAs": [url for _, url in SAME_AS],
        "worksFor": {"@id": ORG_ID},
        "workExample": [book_ref(b) for b in BOOKS],
        "subjectOf": {"@type": "WebPage", "@id": BIO_URL + "#webpage", "url": BIO_URL, "name": "Who Is Anjalina Vatsa? Biography"},
    }


def venture_nodes():
    return [
        {
            "@type": v["type"],
            "@id": v["id"],
            "name": v["name"],
            "url": v["url"],
            "description": v["description"],
            "founder": {"@id": PERSON_ID},
            "parentOrganization": {"@id": ORG_ID},
        }
        for v in VENTURES
    ]

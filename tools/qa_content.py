# -*- coding: utf-8 -*-
"""
Content for fashion-qa.html  (Anjalina Vatsa — Fashion Q&A).

Edit this file, then run:   python3 tools/build_fashion_qa.py
The visible page AND the FAQPage JSON-LD are generated from the same data,
so they always stay in sync (Google requires the schema to match visible text).

Item fields
  id     short slug used as the #anchor
  q      the question — phrase it the way people actually search
  a      list of HTML paragraphs; the FIRST one is the "direct answer" (keep it
         ~30-55 words: that is what Google lifts into featured snippets)
  myth   (optional) the myth being busted — renders the "MYTH" badge
  src    (optional) list of (label, url) citations
  lang   (optional) "hi" for Hindi items
"""

MYNTRA = "https://blog.myntra.com/mynthesis-india-fashion-report-myntra-kantarwhats-your-citys-style-code-myntra-and-kantar-have-answers/"
BW = "https://www.businessworld.in/article/indian-fashion-shifts-towards-comfort-fusion-and-personalised-style-myntra-report-638022"
BRUT = "https://www.brut.media/in/articles/from-80s-looks-to-garba-outfits-what-indians-searched-for-in-fashion-in-2026"


def L(href, text):
    return '<a href="%s">%s</a>' % (href, text)


def X(href, text):
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (href, text)


STUDIO = L("fashion-studio.html", "Fashion Studio")
GOWNS = L("fashion-studio.html", "designer gowns")

PAGE = {
    "title": "Fashion Q&amp;A: Myths Busted &amp; Style Answers | Anjalina Vatsa",
    "title_plain": "Fashion Q&A: Myths Busted & Style Answers | Anjalina Vatsa",
    "description": "Anjalina Vatsa busts common fashion myths and answers what fashion is, what looking pretty means, why trends matter and what is trending in 2026.",
    "published": "2026-12-21",
    "modified": "2026-12-21",
}

TAKEAWAYS = [
    "<strong>Fashion</strong> is what is current; <strong>style</strong> is how you wear it. You can have style without chasing every trend.",
    "<strong>Fit, proportion, colour and confidence</strong> beat price tags. Expensive does not mean stylish.",
    "<strong>Looking pretty</strong> is personal, not a single face, size or skin tone. Grooming, posture and ease matter as much as clothes.",
    "<strong>Follow trends selectively.</strong> Build on timeless pieces and add one or two trends that genuinely suit you.",
    "<strong>2026 in India</strong> is about comfort-led fits, Indo-Western fusion, corset blouses, earthy and butter-yellow palettes and handcrafted textiles.",
]

SECTIONS = [
    # ------------------------------------------------------------------ 1
    {
        "id": "what-is-fashion",
        "title": "What is <em>fashion?</em>",
        "short": "What is fashion?",
        "intro": "The basics, answered plainly: the definitions people search for most, without the jargon.",
        "items": [
            {
                "id": "what-is-fashion-meaning",
                "q": "What is fashion?",
                "a": [
                    "Fashion is the shared, ever-changing idea of what looks current, desirable and appropriate in clothing, accessories, grooming and attitude at a particular time and place.",
                    "It is shaped by culture, history, cinema, music, designers and, today, social media. But for me, fashion is bigger than fabric: it is the first sentence of your story. What you wear says something before you say a word, which is why I treat it as an art and not a rulebook.",
                ],
            },
            {
                "id": "meaning-of-fashion",
                "q": "What is the meaning of fashion?",
                "a": [
                    "The word “fashion” comes from the Old French <em>façon</em>, which comes from the Latin <em>factio</em>, meaning “a making” or “a manner of doing”. In everyday language it means a popular style of dress at a given moment.",
                    "In a wider sense, fashion means the way we choose to present ourselves: a language of colour, silhouette and fabric that expresses identity, mood and culture.",
                ],
            },
            {
                "id": "fashion-vs-style",
                "q": "What is the difference between fashion and style?",
                "a": [
                    "Fashion is what culture and the industry say is current this season; style is how you personally choose, combine and wear clothes. Fashion changes quickly, while style evolves slowly and stays recognisably yours.",
                    "Wide-leg trousers may be “in fashion”, but style decides whether you wear them with a crisp shirt, a structured jacket or a statement blouse. You can follow fashion without having style, and have strong style without following fashion. The magic is when the two meet. See how to " + L("#find-personal-style", "find your personal style") + ".",
                ],
            },
            {
                "id": "trend-vs-fad-vs-classic",
                "q": "What is the difference between a trend, a fad and a classic?",
                "a": [
                    "A trend is a style that stays popular for a season or a few years; a fad is a short, intense burst that fades quickly; a classic is a timeless piece that stays relevant year after year.",
                    "Think of corset blouses as a trend, a one-week viral look as a fad, and a well-cut black dress or a crisp white shirt as classics. A smart wardrobe is mostly classics, with trends added for freshness and fads treated as optional fun.",
                ],
            },
            {
                "id": "fashion-industry",
                "q": "What is the fashion industry and what does it include?",
                "a": [
                    "The fashion industry is the global business of designing, producing, marketing and selling clothing, footwear, accessories and fragrance, along with the creative work that gives them meaning.",
                    "It includes designers, pattern-makers, manufacturers, retailers, stylists, photographers, models, actors, creative directors, fashion writers and event producers. My own work spans several of these, from the " + STUDIO + " to productions and the " + L("ventures.html#academy", "Modelling Academy") + ".",
                ],
            },
            {
                "id": "types-of-fashion-styles",
                "q": "What are the main types of fashion styles?",
                "a": [
                    "The most commonly searched fashion styles are classic, minimalist, bohemian, streetwear, preppy, vintage, glamorous (occasionwear), ethnic or traditional, and Indo-Western fusion.",
                    "Most people are a blend: a minimalist by day can be a full-glamour evening-gown person at night. Treat these labels as starting points for finding your own dressing style, not boxes to live in.",
                ],
            },
            {
                "id": "fast-slow-sustainable-fashion",
                "q": "What is fast fashion, slow fashion and sustainable fashion?",
                "a": [
                    "Fast fashion is low-cost clothing produced quickly to copy the latest trends; slow fashion focuses on fewer, better-made pieces worn for longer; sustainable fashion aims to reduce environmental and human impact across materials, production and reuse.",
                    "You do not need a new wardrobe to be sustainable. Buying fewer pieces you truly love, choosing quality and fit, repeating outfits and restyling what you already own is the most practical form of conscious fashion.",
                ],
            },
        ],
    },
    # ------------------------------------------------------------------ 2
    {
        "id": "fashion-myths",
        "title": "Fashion myths, <em>busted</em>",
        "short": "Fashion myths, busted",
        "intro": "The beliefs that make dressing feel harder, costlier and more intimidating than it should be, and what I actually think about each one.",
        "items": [
            {
                "id": "do-you-have-to-follow-trends",
                "myth": "You must follow every trend to be fashionable.",
                "q": "Do you have to follow trends to be fashionable?",
                "a": [
                    "No. Being fashionable means knowing what is current and choosing what suits you, not copying everything. The best-dressed people edit trends rather than obey them.",
                    "Pick one or two trends that genuinely feel like you and build them around timeless basics. If a trend does not suit your body, budget, climate or personality, skipping it is a style decision, not a failure.",
                ],
            },
            {
                "id": "does-expensive-mean-stylish",
                "myth": "Expensive clothes mean better style.",
                "q": "Does expensive clothing mean better style?",
                "a": [
                    "No. Style comes from fit, proportion, colour, fabric and confidence, not from the price tag. A well-fitted, thoughtfully styled outfit at any budget beats an ill-fitting designer piece.",
                    "Spend where it counts: tailoring, a few quality staples and occasion pieces you will wear again. Fit is the cheapest luxury there is.",
                ],
            },
            {
                "id": "is-fashion-only-for-slim-tall-fair",
                "myth": "Fashion is only for slim, tall or fair people.",
                "q": "Is fashion only for slim, tall or fair-skinned people?",
                "a": [
                    "Absolutely not. No size, height, skin tone or age decides who gets to be stylish. Fashion belongs to everyone who enjoys it.",
                    "Industry images have been narrow for too long, but good design works on real bodies. Look for the right fit, colours you love and silhouettes that make you feel at ease. That is what looks good on camera and in life, and it is why every piece in the " + STUDIO + " is offered from XS to XL.",
                ],
            },
            {
                "id": "is-fashion-shallow-or-vain",
                "myth": "Fashion is shallow and vain.",
                "q": "Is fashion shallow or vain?",
                "a": [
                    "No. Fashion is a form of communication, culture and art, and an industry that employs millions. Caring about how you present yourself is self-respect, not vanity.",
                    "Clothes protect us, mark celebrations, signal belonging and express identity. Vanity is when appearance becomes the only thing you value; taking joy in dressing well is entirely different.",
                ],
            },
            {
                "id": "is-fashion-only-for-women",
                "myth": "Fashion is only for women.",
                "q": "Is fashion only for women?",
                "a": [
                    "No. Fashion is for everyone. Menswear, gender-neutral clothing and grooming are major, fast-growing parts of the industry, and style questions are universal.",
                    "Even Google’s list of India’s fastest-rising fashion and style searches for 2026 included a men’s grooming look, the “Italian beard style”, alongside the Diwali and Garba outfit searches.",
                ],
                "src": [("Google Year in Search 2026, via Brut India", BRUT)],
            },
            {
                "id": "does-black-make-you-look-slim",
                "myth": "Only black makes you look slim.",
                "q": "Does black really make you look slimmer?",
                "a": [
                    "Not necessarily. Black can look sleek, but fit, structure, fabric and tonal dressing do far more than colour. A badly fitted black outfit will not flatter anyone.",
                    "Deep jewel shades, monochrome looks and clean vertical lines create the same long, streamlined effect. And remember: looking “slimmer” should never be the only goal of getting dressed. Dress to feel confident and comfortable.",
                ],
            },
            {
                "id": "can-short-women-wear-gowns",
                "myth": "Short or petite women can’t wear gowns or long dresses.",
                "q": "Can short or petite women wear gowns and long dresses?",
                "a": [
                    "Yes. Petite women can wear gowns beautifully. The secret is proportion: a defined or high waist, a hem that just skims the floor and one continuous colour line.",
                    "Wear heels or platforms if you like, choose lighter fabrics that do not overwhelm the frame and avoid excess volume at the hem. A good tailor can adjust length in minutes. Explore " + GOWNS + " in sizes XS to XL.",
                ],
            },
            {
                "id": "are-fashion-rules-real",
                "myth": "There are strict rules: never mix gold and silver, shoes must match the bag, no white after a certain date.",
                "q": "Are fashion rules real, like not mixing gold and silver?",
                "a": [
                    "Most “rules” are guidelines that became habits. You can mix gold and silver, pair prints and skip matching sets. What matters is that the look feels intentional and balanced.",
                    "Real principles such as good fit, balanced proportion and one clear focal point are genuinely useful. Rigid rules like “no white after Labour Day” are just old etiquette. Break a rule only when you know why you are breaking it, and do it with confidence.",
                ],
            },
            {
                "id": "is-it-ok-to-repeat-outfits",
                "myth": "Wearing the same outfit twice is embarrassing.",
                "q": "Is it okay to repeat outfits?",
                "a": [
                    "Yes. Repeating outfits is smart, stylish and sustainable. Nobody keeps count of your wardrobe except you.",
                    "Restyle a favourite gown with different jewellery, a jacket or a new hairstyle and it becomes a new look. Repeating also shows that you value quality over quantity.",
                ],
            },
            {
                "id": "is-there-an-age-limit-for-clothes",
                "myth": "There is an age limit for certain clothes.",
                "q": "Is there an age limit for wearing gowns, short dresses or bold colours?",
                "a": [
                    "No. Age is not a dress code. Comfort, occasion and personal taste matter far more than your birthday.",
                    "Dress for the event and for how you want to feel. Elegance, fit and quality look good at every age, and confidence never expires.",
                ],
            },
            {
                "id": "is-ethnic-wear-outdated",
                "myth": "Ethnic and traditional wear is outdated.",
                "q": "Is ethnic and traditional wear outdated?",
                "a": [
                    "No. It is thriving and being reinvented. Indian retail data for 2026 shows strong growth in Indo-Western sarees, Ajrakh and block-print kurtas, and modern Anarkalis.",
                    "Myntra’s “Mynthesis” report found searches for ready-to-wear Indo-Western sarees up 74% and Ajrakh kurtis up 72% on its platform. Heritage craft is simply being worn in fresher cuts, which is a real style opportunity.",
                ],
                "src": [("Myntra Mynthesis report, 2026", MYNTRA)],
            },
            {
                "id": "is-designer-wear-only-for-celebrities",
                "myth": "Designer clothing is only for celebrities and big weddings.",
                "q": "Is designer wear only for celebrities and big events?",
                "a": [
                    "No. Designer occasionwear is for anyone who wants a piece made with intention: for birthdays, anniversaries, parties, receptions, photoshoots or simply because you want to feel special.",
                    "You do not need a red carpet to wear a gown. Pieces like the ones in the " + STUDIO + " are made to be worn, remembered and restyled.",
                ],
            },
            {
                "id": "do-you-need-a-big-wardrobe",
                "myth": "You need a huge wardrobe to look stylish.",
                "q": "Do you need a big wardrobe to look stylish?",
                "a": [
                    "No. A small, well-chosen wardrobe with strong basics, a few statement pieces and good accessories can create dozens of looks.",
                    "Edit before you shop: wear what you own, notice what you reach for, and fill gaps rather than adding more of the same. The best wardrobes are curated, not crowded.",
                ],
            },
        ],
    },
    # ------------------------------------------------------------------ 3
    {
        "id": "dressing-style",
        "title": "Dressing style &amp; <em>personal style</em>",
        "short": "Dressing &amp; personal style",
        "intro": "How to work out what suits you, dress with intention and look put-together every day.",
        "items": [
            {
                "id": "what-is-dressing-style",
                "q": "What is a dressing style?",
                "a": [
                    "A dressing style is the consistent way you choose, combine and wear clothes: your preferred silhouettes, colours, fabrics and accessories. It is how people recognise your look.",
                    "Classic, bohemian, minimalist, edgy, ethnic and glamorous are common labels, but your own style is usually a mix shaped by your lifestyle, culture, body, climate and mood.",
                ],
            },
            {
                "id": "find-personal-style",
                "q": "How do I find my personal style?",
                "a": [
                    "Notice what you already love wearing, collect inspiration, identify the colours, fits and fabrics you keep returning to, and experiment in small steps until a pattern emerges.",
                    "A simple method: (1) wear what you own for a week and note what feels like you, (2) save ten looks you love and spot the common threads, (3) choose a colour palette, (4) buy fewer, better pieces, (5) repeat what works. Personal style is something you arrive at over time, not overnight.",
                ],
            },
            {
                "id": "dress-well-on-a-budget",
                "q": "How can I dress well on a budget?",
                "a": [
                    "Dress well on a budget by prioritising fit, buying versatile basics, choosing quality fabrics over quantity, and adding personality through accessories, styling and tailoring.",
                    "Alter instead of replacing, shop your own wardrobe first, borrow or rent occasion pieces, and invest in a few items you will wear many times. Budget never limits style; habits do.",
                ],
            },
            {
                "id": "dress-for-body-shape",
                "q": "How do I dress for my body shape?",
                "a": [
                    "Choose clothes that fit well and make you feel comfortable, then use proportion to highlight what you love. There is no single “right” shape, only the right fit.",
                    "Structured shoulders can balance wider hips, defined waists add shape to straight silhouettes and flowing fabrics add movement to lean frames, but these are tools, not rules. If you love it and it fits, wear it.",
                ],
            },
            {
                "id": "colours-for-your-skin-tone",
                "q": "What colours suit my skin tone?",
                "a": [
                    "Colours suit you depending on your undertone (warm, cool or neutral) and on the contrast between your skin, hair and eyes. Hold fabrics near your face in daylight and see which make your skin look healthy and bright.",
                    "I love jewel shades like emerald, royal blue, ruby and deep plum, and warm metallics like gold and champagne, on many Indian skin tones, but personal taste matters more than any chart. Trust the mirror, not a rule.",
                ],
            },
            {
                "id": "what-is-a-capsule-wardrobe",
                "q": "What is a capsule wardrobe and does it work in India?",
                "a": [
                    "A capsule wardrobe is a small collection of versatile, mix-and-match pieces that work together for many outfits. It usually includes classics in a limited colour palette plus a few seasonal accents.",
                    "It works well in India: add a few ethnic staples (a good kurta set, a saree or lehenga) and a couple of gowns or dresses for occasions, and you can dress for work, festivals and parties without buying more.",
                ],
            },
            {
                "id": "how-to-look-classy-and-elegant",
                "q": "How can I look classy and elegant?",
                "a": [
                    "Look classy by prioritising fit, clean lines, quality fabrics, a restrained colour palette and good grooming. Elegance is about polish and ease, not about wearing more.",
                    "Choose one statement element per outfit (a gown’s sequins, bold earrings or a striking colour) and keep everything else quiet. Good posture, pressed clothes, clean shoes and a signature perfume make any outfit look expensive.",
                ],
            },
            {
                "id": "how-to-accessorise",
                "q": "How do I accessorise an outfit?",
                "a": [
                    "Accessorise by choosing one focal point, such as statement earrings, a necklace or a clutch, and keeping everything else simple. Match your metal tones and balance proportions with the neckline and hairstyle.",
                    "With a high neckline, go for earrings; with a plain neckline, a necklace; with heavy embroidery or sequins, minimal jewellery. Less, placed well, is more.",
                ],
            },
            {
                "id": "how-to-choose-and-wear-perfume",
                "q": "How do I choose and wear perfume?",
                "a": [
                    "Choose a perfume by testing it on your skin and letting it settle for 20 to 30 minutes before deciding, because the notes change as they warm up. Apply it to pulse points such as the wrists and neck.",
                    "Lighter fragrances suit daytime and warm weather; richer ones suit evenings. Spray, do not rub, and let it become your signature. Fragrance is part of the " + STUDIO + " lifestyle range.",
                ],
            },
            {
                "id": "fit-matters-more-than-brand",
                "q": "Why does fit matter more than brand?",
                "a": [
                    "Because fit decides how clothes drape, move and look on you. A perfectly fitted outfit looks premium; a poorly fitted one looks ordinary, whatever the label says.",
                    "Check the shoulder seams, sleeve length, waist and hem. A good tailor is the most underrated stylist you can have. When ordering a gown, always confirm your size, measurements and the occasion.",
                ],
            },
        ],
    },
    # ------------------------------------------------------------------ 4
    {
        "id": "looking-pretty",
        "title": "What does it mean to <em>look pretty?</em>",
        "short": "What does “looking pretty” mean?",
        "intro": "Beauty, confidence and grooming, answered honestly.",
        "items": [
            {
                "id": "what-does-looking-pretty-mean",
                "q": "What does it mean to look pretty?",
                "a": [
                    "To look pretty is to appear pleasing, polished and attractive, but what feels pretty is personal, cultural and changes over time. Today it increasingly means looking like the best, most confident version of yourself.",
                    "It is not one face, size or skin tone. It is the sum of grooming, fit, colour, expression and energy, which is why two people in the same dress can look completely different.",
                ],
            },
            {
                "id": "is-pretty-only-face-or-body",
                "q": "Is looking pretty only about your face or body?",
                "a": [
                    "No. Features are a small part. Posture, expression, grooming, how well your clothes fit and the confidence you carry shape how attractive someone appears.",
                    "People remember how you made them feel. Warmth, ease and presence often outshine any physical feature.",
                ],
            },
            {
                "id": "who-decides-beauty-standards",
                "q": "Who decides what is pretty? What are beauty standards?",
                "a": [
                    "Beauty standards are shaped by culture, media, history and marketing, and they change across eras and regions. They are not universal truths.",
                    "From films to filters, narrow images have shaped how we see ourselves. Awareness lets you choose what you accept. I believe in an identity-first view of beauty: the look that feels like you is the look that works.",
                ],
            },
            {
                "id": "look-pretty-without-makeup",
                "q": "How can I look pretty without makeup?",
                "a": [
                    "Look pretty without makeup through skincare, hydration, enough sleep, healthy hair, good posture, a warm smile and clothes in colours that flatter your complexion.",
                    "A well-fitted outfit, clean nails, neat brows, groomed hair and a favourite perfume do more than layers of makeup. Makeup is a tool, not a requirement.",
                ],
            },
            {
                "id": "does-confidence-make-you-attractive",
                "q": "Does confidence really make you look more attractive?",
                "a": [
                    "Yes. Confidence changes posture, expression and the way you move, all of which strongly influence how others perceive you.",
                    "Wearing something you feel great in is the quickest route to confidence. That is why I say style is an art and identity is everything.",
                ],
            },
            {
                "id": "is-it-wrong-to-want-to-look-pretty",
                "q": "Is it wrong to want to look pretty?",
                "a": [
                    "No. Wanting to look and feel good is natural and healthy, as long as it does not become your only measure of worth.",
                    "Enjoying clothes, makeup and grooming can be empowering. The key is doing it for yourself, not to meet someone else’s standard.",
                ],
            },
            {
                "id": "look-presentable-every-day",
                "q": "How do I look presentable and well-groomed every day?",
                "a": [
                    "Be presentable with clean, pressed, well-fitting clothes, tidy hair, fresh breath, trimmed nails, polished footwear and a light fragrance.",
                    "Lay out your outfit the night before, keep a few go-to looks on repeat and carry small basics such as a comb, lip balm and a mini perfume.",
                ],
            },
            {
                "id": "pretty-vs-beautiful-vs-elegant-vs-stylish",
                "q": "What is the difference between pretty, beautiful, elegant and stylish?",
                "a": [
                    "Pretty usually describes a pleasing appearance, beautiful suggests deeper or more striking appeal, elegant means refined grace, and stylish means having a distinct, fashionable personal look.",
                    "You can be all four. The most lasting are elegance and style, because they come from choices and bearing rather than features.",
                ],
            },
        ],
    },
    # ------------------------------------------------------------------ 5
    {
        "id": "why-fashion-matters",
        "title": "Why <em>fashion</em> matters",
        "short": "Why fashion matters",
        "intro": "Why we dress the way we do, why trends keep changing, and whether we really need to keep up with them.",
        "items": [
            {
                "id": "why-is-fashion-important",
                "q": "Why is fashion important?",
                "a": [
                    "Fashion matters because it expresses identity, shapes first impressions, influences confidence, preserves culture and supports a huge creative economy.",
                    "It is also a daily practice: everyone gets dressed. How consciously we do it affects how we feel and how the world reads us.",
                ],
            },
            {
                "id": "why-follow-trending-fashion",
                "q": "Why do we need to follow trending fashion?",
                "a": [
                    "We do not have to, but staying aware of trends helps you look current, discover new silhouettes and colours, speak the visual language of your industry and keep your wardrobe fresh.",
                    "Trends are useful inspiration, especially if you work in fashion, media, modelling or acting, where visual relevance matters. For everyone else, align with trends selectively: adopt what flatters you and ignore the rest.",
                ],
            },
            {
                "id": "follow-trends-without-losing-identity",
                "q": "How do I follow trends without losing my identity?",
                "a": [
                    "Anchor your wardrobe in timeless pieces you love, then add trends through accessories, colour or one statement item.",
                    "Ask three questions before buying a trend: Does it fit me? Does it suit my life? Will I wear it at least ten times? If the answer is yes, bring it in.",
                ],
            },
            {
                "id": "why-do-fashion-trends-change",
                "q": "Why do fashion trends change so fast?",
                "a": [
                    "Trends change quickly because of seasonal collections, social media, celebrity influence and an industry that profits from newness. Styles also tend to revisit past decades every 20 years or so.",
                    "The “80s look”, one of India’s breakout Google fashion searches of 2026, is a perfect example of nostalgia returning. This is exactly why timeless dressing matters: it keeps you stylish while trends come and go.",
                ],
                "src": [("Google Year in Search 2026, via Brut India", BRUT)],
            },
            {
                "id": "how-do-clothes-affect-how-i-feel",
                "q": "How do clothes affect the way I feel?",
                "a": [
                    "Research on “enclothed cognition” suggests clothes can influence mood and behaviour, depending on what they symbolise to us and whether we are actually wearing them.",
                    "The findings are still debated, but everyday experience agrees: when you feel good in your clothes, you stand taller and walk differently. Dressing like the person you want to be that day can change how you carry yourself.",
                ],
            },
            {
                "id": "do-clothes-affect-first-impressions",
                "q": "Do clothes really affect first impressions and careers?",
                "a": [
                    "Yes. People form quick impressions from appearance, so clothing can influence how competent, creative or approachable you seem, especially in interviews, auditions and client meetings.",
                    "Dress to suit the setting and the message you want to send. In creative careers like modelling and acting, your presentation is part of your professional toolkit.",
                ],
            },
            {
                "id": "fashion-as-self-expression-and-culture",
                "q": "Is fashion a form of self-expression and culture?",
                "a": [
                    "Yes. Fashion is one of the oldest ways humans express identity, belonging, faith, status and creativity, from regional weaves to runway couture.",
                    "Indian dress traditions show this beautifully: Ajrakh, block print, Kota Doria and zardozi carry histories in thread. Wearing them is wearing heritage.",
                ],
            },
            {
                "id": "why-celebrities-and-social-media-influence-fashion",
                "q": "Why do celebrities and social media influence what we wear?",
                "a": [
                    "Because we look to people we admire for cues about what is desirable, and social media makes those cues instant and constant.",
                    "Inspiration is healthy; imitation without reflection is not. Ask whether a look suits your life, not just whether it is trending.",
                ],
            },
        ],
    },
    # ------------------------------------------------------------------ 6
    {
        "id": "trending-fashion-2026",
        "title": "Trending now: <em>fashion in 2026–27</em>",
        "short": "Trending fashion 2026–27",
        "intro": "What India is searching for and how to wear it. Trend data comes from published 2026 reports and is linked wherever it is quoted.",
        "items": [
            {
                "id": "top-fashion-trends-2026",
                "q": "What are the top fashion trends right now (2026)?",
                "a": [
                    "The biggest 2026 trends in India are comfort-led silhouettes like wide-leg pants and baggy jeans, Indo-Western fusion, statement corset blouses, earthy and butter-yellow palettes, handcrafted textiles and expressive “dopamine” dressing.",
                    "Myntra’s “Mynthesis” report on 2026 search data found searches for corset tops and blouses up 400%, butter yellow dresses up 135% and ready-to-wear Indo-Western sarees up 74%.",
                ],
                "src": [("Myntra Mynthesis report, 2026", MYNTRA)],
            },
            {
                "id": "what-is-indo-western-fashion",
                "q": "What is Indo-Western fashion?",
                "a": [
                    "Indo-Western fashion blends Indian garments, crafts or silhouettes with Western cuts, such as a pre-draped saree with a corset blouse, an Anarkali gown, a dhoti skirt or a kurta with tailored trousers.",
                    "It is one of the fastest-growing categories because it lets you honour tradition while dressing for modern life, especially for weddings, cocktail parties and festive events.",
                ],
                "src": [("Business World on the Myntra report", BW)],
            },
            {
                "id": "what-is-a-corset-blouse",
                "q": "What is a corset blouse and how do I style it?",
                "a": [
                    "A corset blouse is a fitted, structured blouse with boning or lace-up detailing that shapes the torso, worn with sarees, lehengas, skirts or even tailored trousers.",
                    "Keep the bottom half simple, such as a flowing saree or skirt, so the blouse is the statement. Choose a comfortable fit with a good lining and balance it with minimal jewellery or bold earrings.",
                ],
            },
            {
                "id": "what-is-dopamine-dressing",
                "q": "What is dopamine dressing?",
                "a": [
                    "Dopamine dressing means wearing bright, joyful colours, prints and textures chosen to lift your mood.",
                    "Reports on Myntra’s 2026 data show searches for dopamine dressing growing 105%. Start small: a bold bag, a scarf or one vivid piece with neutrals. If loud is not you, simply pick the shade that makes you smile.",
                ],
                "src": [("Business World on the Myntra report", BW)],
            },
            {
                "id": "trending-colours-2026",
                "q": "Which colours are trending in 2026?",
                "a": [
                    "Butter yellow, persimmon orange and earthy tones lead the 2026 conversation, alongside classic neutrals and rich festive jewel shades.",
                    "Trend colours work best as accents or when they match your undertone. For occasionwear, deep reds, emerald, royal blue and champagne gold never go out of style.",
                ],
                "src": [("Business World on the Myntra report", BW)],
            },
            {
                "id": "top-google-fashion-searches-india-2026",
                "q": "What were India’s top Google fashion searches in 2026?",
                "a": [
                    "Google’s Year in Search 2026 for India listed the 80s look, Italian beard style, Radha Rani look, Diwali outfit and Garba outfit among its fastest-rising fashion and style queries.",
                    "The list tracks sharp jumps in interest, not overall volume. It shows how closely fashion in India follows festivals, culture and nostalgia.",
                ],
                "src": [("Google Year in Search 2026, via Brut India", BRUT)],
            },
            {
                "id": "what-is-quiet-luxury",
                "q": "What is quiet luxury and old money style?",
                "a": [
                    "Quiet luxury is an understated look built on quality fabrics, perfect fit, neutral colours and no visible logos: wealth whispered through craftsmanship rather than shouted through branding.",
                    "You can borrow it at any budget by choosing clean lines, natural textures and well-tailored pieces. It is the opposite of micro-trends, and it pairs beautifully with one statement accessory.",
                ],
            },
            {
                "id": "what-is-a-micro-trend",
                "q": "What is a micro-trend and should I follow it?",
                "a": [
                    "A micro-trend is a short-lived style that explodes on social media and fades within weeks or months. Enjoy them for fun, but build your wardrobe on lasting pieces.",
                    "Try a micro-trend through accessories or borrowed pieces first. If you still love it after a month, it was worth it.",
                ],
            },
            {
                "id": "are-gowns-in-fashion",
                "q": "Are gowns still in fashion?",
                "a": [
                    "Yes. Gowns remain a top choice for receptions, cocktail parties, engagements, anniversaries and photoshoots, and Indo-Western gown silhouettes such as the Anarkali gown are rising.",
                    "Satin, sequins, ruffles and column silhouettes are especially strong in royal blue, emerald, ivory, champagne gold and classic red. Browse " + GOWNS + " in the Fashion Studio.",
                ],
            },
            {
                "id": "fashion-trends-for-2027",
                "q": "Which fashion trends will last into 2027?",
                "a": [
                    "Trends with staying power are comfort-led fits, Indo-Western fusion, handcrafted and block-print textiles, personalised style and versatile pieces that move from day to night.",
                    "This is an informed expectation based on 2026 search and retail data, not a guarantee. Trends that solve real needs such as comfort, versatility and cultural pride tend to last longer than those that only look new.",
                ],
            },
        ],
    },
    # ------------------------------------------------------------------ 7
    {
        "id": "what-to-wear",
        "title": "What to wear: <em>occasions &amp; events</em>",
        "short": "What to wear for occasions",
        "intro": "Dressing for parties, festivals and weddings, from gowns to Garba.",
        "items": [
            {
                "id": "what-to-wear-cocktail-party-reception",
                "q": "What should I wear to a cocktail party or wedding reception?",
                "a": [
                    "A gown, a sequin or satin cocktail dress or an Indo-Western saree is perfect for a cocktail party or reception. Choose something with shine, structure or drama and keep accessories refined.",
                    "Pair a statement dress with minimal jewellery, a clutch and comfortable heels. See the " + L("fashion-studio.html", "Fashion Studio occasion collection") + " for ideas.",
                ],
            },
            {
                "id": "gown-vs-evening-gown-vs-ball-gown-vs-cocktail-dress",
                "q": "What is the difference between a gown, an evening gown, a ball gown and a cocktail dress?",
                "a": [
                    "A gown is a long, formal dress; an evening gown is a floor-length gown for formal night events; a ball gown has a fitted bodice and a very full skirt; a cocktail dress is shorter, usually knee-length or midi, for semi-formal parties.",
                    "Choose by dress code: black-tie events call for an evening gown, grand occasions for a ball gown, and parties or receptions for a cocktail dress.",
                ],
            },
            {
                "id": "what-to-wear-for-diwali",
                "q": "What should I wear for Diwali?",
                "a": [
                    "For Diwali, choose festive Indian wear such as a saree, lehenga, Anarkali or a coordinated ethnic set in rich colours like red, gold, emerald or royal blue.",
                    "“Diwali outfit” was among Google’s fastest-rising fashion searches in India in 2026. Mirror work, gota and zardozi catch the light beautifully. Pick comfortable fabrics for puja and add sparkle for the evening.",
                ],
                "src": [("Google Year in Search 2026, via Brut India", BRUT)],
            },
            {
                "id": "what-to-wear-for-garba-navratri",
                "q": "What should I wear to a Garba or Navratri night?",
                "a": [
                    "Wear a chaniya choli or a lightweight lehenga in vivid colours with mirror work, plus oxidised jewellery and comfortable footwear for dancing.",
                    "“Garba outfit” was another of India’s fastest-rising fashion searches in 2026. Choose breathable fabrics and a hem you can move in, so you can dance all night.",
                ],
                "src": [("Google Year in Search 2026, via Brut India", BRUT)],
            },
            {
                "id": "what-to-wear-as-a-wedding-guest",
                "q": "What should a wedding guest wear?",
                "a": [
                    "Dress to match the event’s dress code and tone: ethnic wear for traditional ceremonies, richer glamour for sangeet and reception, and softer tones for mehendi. Traditionally, guests avoid white, ivory and bridal red.",
                    "When unsure, ask the hosts, consider the weather and the amount of sitting, standing and dancing, and make sure your outfit lets you enjoy the day.",
                ],
            },
            {
                "id": "what-colour-gown-for-a-party",
                "q": "What colour gown should I wear to a party?",
                "a": [
                    "Choose a colour that complements your undertone and the setting: red for drama, emerald or royal blue for richness, champagne gold or ivory for elegance, and black for timeless sophistication.",
                    "Consider the lighting and your accessories as well. Jewel tones photograph beautifully, and metallics shine under evening light. Browse " + GOWNS + " in these colours.",
                ],
            },
            {
                "id": "what-to-wear-on-new-years-eve",
                "q": "What should I wear on New Year’s Eve?",
                "a": [
                    "Wear something that sparkles and lets you move: a sequin dress, a satin gown, metallic tones or a black statement piece with bold accessories.",
                    "Plan footwear you can last the night in, a wrap for cooler evenings and your fitting or order well in advance, because party-wear demand spikes every December.",
                ],
            },
            {
                "id": "how-to-order-a-gown-in-the-right-size",
                "q": "How do I order a gown online and get the right size?",
                "a": [
                    "Check the size chart, measure your bust, waist and hips, note the occasion and confirm details with the seller before you pay.",
                    "At the " + STUDIO + ", every listed piece is offered in sizes XS to XL. Add pieces to your enquiry bag and confirm size, availability and delivery with the studio on WhatsApp.",
                ],
            },
        ],
    },
    # ------------------------------------------------------------------ 8
    {
        "id": "modelling-and-fashion-careers",
        "title": "Modelling, acting &amp; <em>fashion careers</em>",
        "short": "Modelling &amp; fashion careers",
        "intro": "Practical answers for anyone who dreams of the runway, the camera or a career in fashion.",
        "items": [
            {
                "id": "how-to-become-a-model-in-india",
                "q": "How do I become a model in India?",
                "a": [
                    "Start by building a portfolio of professional photographs, learning runway and posing basics, registering with reputable agencies or casting platforms and attending auditions consistently.",
                    "Good training builds confidence, runway presence and professional discipline, which is the focus of the " + L("ventures.html#academy", "Modelling Academy") + ". Persistence matters more than any single look.",
                ],
            },
            {
                "id": "height-requirement-for-modelling",
                "q": "Is there a height requirement for modelling?",
                "a": [
                    "Runway and high-fashion modelling often prefer taller heights (commonly around 5’7” for women and 5’10” for men), but commercial, catalogue, fitness, petite, hand and plus-size modelling have different requirements.",
                    "Requirements vary by agency and client. Strong expression, versatility, professionalism and a good portfolio count for a great deal.",
                ],
            },
            {
                "id": "how-to-avoid-modelling-scams",
                "q": "How can I avoid modelling scams?",
                "a": [
                    "Be careful of anyone who demands large upfront fees for “guaranteed” work, pressures you to sign quickly or contacts you only through social-media messages.",
                    "Research the agency, ask for written contracts, never share personal documents casually, tell someone where you are going for shoots and trust your instincts.",
                ],
            },
            {
                "id": "what-is-a-modelling-portfolio",
                "q": "What is a modelling portfolio and how do I build one?",
                "a": [
                    "A modelling portfolio is a curated set of professional images that shows your range: headshots, full-length shots and a few styled looks.",
                    "Start with clean, natural-light photographs, then add editorial and styled looks. Prefer quality over quantity and update it regularly. See examples in the " + L("portfolio.html", "portfolio") + ".",
                ],
            },
            {
                "id": "how-to-start-acting-as-a-model",
                "q": "How do I start an acting career as a model?",
                "a": [
                    "Take acting workshops, perform in small productions, build a showreel and profile, and audition regularly. Modelling helps with camera comfort, but acting also needs training.",
                    "If you are interested in modelling or acting opportunities, " + L("contact.html?interest=Modelling%20%2F%20Acting", "send an enquiry") + " and introduce yourself.",
                ],
            },
            {
                "id": "is-fashion-a-good-career-in-india",
                "q": "Is fashion a good career in India?",
                "a": [
                    "Yes. Fashion offers careers in design, styling, merchandising, modelling, photography, creative direction, retail, journalism and entrepreneurship, and India’s market keeps growing.",
                    "Combine creativity with business skills, start with real projects, build a portfolio and stay curious. Many of the best careers in fashion are built, not handed out.",
                ],
            },
            {
                "id": "what-does-a-creative-director-do",
                "q": "What does a creative director do in fashion?",
                "a": [
                    "A creative director shapes the overall vision of a brand, collection, shoot or campaign, deciding the concept, colour, styling, casting and mood so that everything tells one story.",
                    "For me, it is about seeing the finished frame long before the first light is set. Learn more " + L("about.html", "about my work") + ".",
                ],
            },
        ],
    },
    # ------------------------------------------------------------------ 9
    {
        "id": "fashion-terms",
        "title": "Fashion world <em>terms explained</em>",
        "short": "Fashion terms explained",
        "intro": "A plain-language glossary of the words you hear on the runway and in the fashion press.",
        "items": [
            {
                "id": "what-is-haute-couture",
                "q": "What is haute couture?",
                "a": [
                    "Haute couture (French for “high sewing”) is custom-made, handcrafted clothing created for individual clients, historically protected as a term by the Chambre Syndicale in Paris.",
                    "It differs from ready-to-wear, which is produced in standard sizes. Couture is where the art of fashion is pushed to its limits.",
                ],
            },
            {
                "id": "couture-vs-pret-a-porter-vs-ready-to-wear",
                "q": "What is the difference between couture, prêt-à-porter and ready-to-wear?",
                "a": [
                    "Couture is made-to-measure and handcrafted; prêt-à-porter (French for “ready to wear”) and ready-to-wear refer to designer or branded clothing produced in standard sizes.",
                    "Mass-market and fast fashion are also ready-to-wear, but at lower price points and in larger volumes.",
                ],
            },
            {
                "id": "what-is-a-lookbook",
                "q": "What is a lookbook?",
                "a": [
                    "A lookbook is a curated set of photographs showcasing a collection or a stylist’s work, used to sell, inspire and communicate a brand’s aesthetic.",
                    "You can create a personal lookbook of outfits you love to discover your own style.",
                ],
            },
            {
                "id": "what-is-a-silhouette",
                "q": "What is a silhouette in fashion?",
                "a": [
                    "A silhouette is the overall outline or shape of a garment or outfit, such as A-line, column, mermaid, ball gown, empire or oversized.",
                    "It is the first thing the eye reads, so choosing a silhouette that suits the occasion and your comfort matters more than any small detail.",
                ],
            },
            {
                "id": "what-is-fashion-styling",
                "q": "What is fashion styling and what does a stylist do?",
                "a": [
                    "Fashion styling is the art of selecting and combining clothes, accessories and grooming to create a complete look for a person, shoot, show or campaign.",
                    "A stylist translates a concept into an outfit: sourcing pieces, balancing colour and proportion, and making sure the look tells the right story.",
                ],
            },
            {
                "id": "what-is-a-runway-walk",
                "q": "What is a runway walk (ramp walk)?",
                "a": [
                    "A runway or ramp walk is the way models walk during a fashion show to present clothing: confident posture, a steady pace, deliberate turns and a focused expression.",
                    "It can be learned with practice. Building runway presence is a core part of the " + L("ventures.html#academy", "Modelling Academy") + ".",
                ],
            },
            {
                "id": "what-is-an-editorial-shoot",
                "q": "What is an editorial shoot?",
                "a": [
                    "An editorial shoot is a conceptual, story-driven photoshoot created for magazines, brands or portfolios, focused on mood and narrative rather than simply selling a product.",
                    "Runway, editorial and campaign looks together tell a model’s or brand’s visual story. See the " + L("portfolio.html", "portfolio") + ".",
                ],
            },
        ],
    },
    # ------------------------------------------------------------------ 10
    {
        "id": "fashion-qa-hindi",
        "lang": "hi",
        "title": "फैशन प्रश्नोत्तर <em>(हिंदी में)</em>",
        "short": "फैशन प्रश्नोत्तर (हिंदी)",
        "intro": "हिंदी में पूछे जाने वाले सबसे आम फैशन सवालों के सरल जवाब।",
        "items": [
            {
                "id": "fashion-kya-hai",
                "lang": "hi",
                "q": "फैशन क्या है?",
                "a": [
                    "फैशन किसी समय और स्थान पर कपड़ों, एक्सेसरीज़ और पहनावे के उस अंदाज़ को कहते हैं जिसे लोग आधुनिक, पसंदीदा और उपयुक्त मानते हैं। यह समय के साथ बदलता रहता है।",
                    "मेरे लिए फैशन सिर्फ़ कपड़े नहीं, बल्कि आपकी पहचान और आपकी कहानी की पहली पंक्ति है।",
                ],
            },
            {
                "id": "fashion-aur-style-mein-antar",
                "lang": "hi",
                "q": "फैशन और स्टाइल में क्या अंतर है?",
                "a": [
                    "फैशन वह है जो किसी मौसम या दौर में चलन में होता है, जबकि स्टाइल वह है जिस तरह आप खुद कपड़ों को चुनते और पहनते हैं। फैशन बदलता रहता है, स्टाइल आपकी पहचान बनकर रहती है।",
                    "आप ट्रेंड को अपनाकर भी अपनी स्टाइल को बनाए रख सकते हैं।",
                ],
            },
            {
                "id": "stylish-dikhne-ke-liye-kya-karen",
                "lang": "hi",
                "q": "स्टाइलिश दिखने के लिए क्या करें?",
                "a": [
                    "स्टाइलिश दिखने के लिए सही फिटिंग के कपड़े चुनें, अपने रंग और बॉडी के अनुसार पहनें, एक्सेसरीज़ सोच-समझकर लगाएँ और आत्मविश्वास के साथ कैरी करें।",
                    "महँगे कपड़ों से ज़्यादा ज़रूरी है साफ़-सुथरा, प्रेस किया हुआ और सही नाप का पहनावा। हल्का परफ़्यूम और अच्छी ग्रूमिंग लुक को पूरा कर देते हैं।",
                ],
            },
            {
                "id": "sundar-dikhne-ka-matlab",
                "lang": "hi",
                "q": "सुंदर दिखने का असली मतलब क्या है?",
                "a": [
                    "सुंदर दिखने का मतलब किसी एक तय चेहरे, रंग या शरीर जैसा दिखना नहीं है। इसका मतलब है अपने सबसे आत्मविश्वासी, साफ़-सुथरे और खुश रूप में दिखना।",
                    "त्वचा और बालों की देखभाल, सही कपड़े, अच्छी मुद्रा और मुस्कान, ये सब मिलकर आपको आकर्षक बनाते हैं। आपकी पहचान ही आपकी सबसे बड़ी खूबसूरती है।",
                ],
            },
            {
                "id": "kya-trend-follow-karna-zaroori-hai",
                "lang": "hi",
                "myth": "हर ट्रेंड को फॉलो करना ज़रूरी है।",
                "q": "क्या फैशन ट्रेंड्स को फॉलो करना ज़रूरी है?",
                "a": [
                    "नहीं, हर ट्रेंड को अपनाना ज़रूरी नहीं है। ट्रेंड से प्रेरणा लें, लेकिन वही चुनें जो आपके शरीर, बजट और व्यक्तित्व पर अच्छा लगे।",
                    "क्लासिक कपड़ों को आधार बनाएँ और ट्रेंड को एक्सेसरीज़ या एक स्टेटमेंट पीस के रूप में जोड़ें।",
                ],
            },
            {
                "id": "kya-mehnge-kapde-se-style-banti-hai",
                "lang": "hi",
                "myth": "महँगे कपड़े पहनने से ही स्टाइल बनती है।",
                "q": "क्या महँगे कपड़े पहनने से ही स्टाइल बनती है?",
                "a": [
                    "नहीं। स्टाइल कीमत से नहीं, बल्कि फिटिंग, रंगों के चुनाव, कपड़े की गुणवत्ता और आत्मविश्वास से बनती है।",
                    "कम बजट में भी सही चुनाव और सही स्टाइलिंग से आप बेहद शानदार दिख सकते हैं।",
                ],
            },
            {
                "id": "personal-style-kaise-khojen",
                "lang": "hi",
                "q": "अपनी पर्सनल स्टाइल कैसे खोजें?",
                "a": [
                    "अपनी अलमारी के उन कपड़ों को पहचानें जिनमें आप सबसे ज़्यादा सहज और आत्मविश्वासी महसूस करते हैं, प्रेरणा इकट्ठा करें और धीरे-धीरे प्रयोग करते हुए अपना अंदाज़ बनाएँ।",
                    "पर्सनल स्टाइल रातों-रात नहीं बनती। यह अनुभव और प्रयोग से निखरती है।",
                ],
            },
        ],
    },
]

# "People also search" chips -> (label, href). Natural-language, query-shaped anchors.
RELATED = [
    ("What is fashion?", "#what-is-fashion-meaning"),
    ("Fashion vs style", "#fashion-vs-style"),
    ("Fashion myths", "#fashion-myths"),
    ("How to find your personal style", "#find-personal-style"),
    ("What does looking pretty mean?", "#what-does-looking-pretty-mean"),
    ("Why follow fashion trends?", "#why-follow-trending-fashion"),
    ("2026 fashion trends India", "#top-fashion-trends-2026"),
    ("Indo-Western fashion", "#what-is-indo-western-fashion"),
    ("What to wear for Diwali", "#what-to-wear-for-diwali"),
    ("Garba outfit ideas", "#what-to-wear-for-garba-navratri"),
    ("Gown vs cocktail dress", "#gown-vs-evening-gown-vs-ball-gown-vs-cocktail-dress"),
    ("Wedding guest outfit", "#what-to-wear-as-a-wedding-guest"),
    ("How to become a model in India", "#how-to-become-a-model-in-india"),
    ("Haute couture meaning", "#what-is-haute-couture"),
    ("फैशन क्या है?", "#fashion-kya-hai"),
    ("Designer gowns", "fashion-studio.html"),
    ("Books by Anjalina Vatsa", "books.html"),
]

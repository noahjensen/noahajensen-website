#!/usr/bin/env python3
"""Builds every page of the site into the repository root.

    python3 build.py

All content lives in this file: the site details just below, then the list of
projects. Styles are in assets/css/site.css. No packages are required; if
Pillow is installed, image sizes are written into the HTML so pages don't jump
while images load.
"""

from html import escape
from pathlib import Path

ROOT = Path(__file__).parent

# ---------------------------------------------------------------- site details

NAME = "Noah Jensen"
BRAND = "iNoahGuy Media"
DOMAIN = "https://inoahnerdmedia.com"
EMAIL = "noahajensen@gmail.com"
PLACE = "Hampton, Minnesota"
REEL_ID = "815uTaa13xI"
REEL_URL = "https://youtu.be/" + REEL_ID
RESUME = "assets/img/Noah_Jensen_Resume.pdf"
DESCRIPTION = (
    "Noah Jensen is a videographer and graphic designer in Hampton, Minnesota. "
    "Demo reel, brand identities, book design, print and web work."
)
LINKS = [
    ("YouTube", "https://www.youtube.com/@iNoahGuy"),
    ("LinkedIn", "https://www.linkedin.com/in/noahjensen"),
    ("GitHub", "https://github.com/noahjensen"),
    ("Twitter", "https://www.twitter.com/inoahnerd"),
]

KINDS = [
    ("identity", "Identity and campaigns"),
    ("books", "Books and type"),
    ("print", "Print"),
    ("web", "Web"),
]

P = "assets/img/portfolio/"

# -------------------------------------------------------------------- projects
# Order here is the order on the home page. Each image is (file, alt text) or
# (file, alt text, caption). Optional "layout" per image: "narrow", "framed",
# "tall" (a scrolling window for very long screenshots).

PROJECTS = [
    dict(
        slug="budlight", title="Bud Light", kind="identity", thumb=1,
        summary="Campaign identity: “Help a bud see the light”",
        text=["""For this project, I was contacted to design a “creative exercise” for Bud Light. My idea was
            to create a fake advertising campaign using a spinoff of their current motto “Grab a bud.” My design
            approach for many of my projects is a very simplistic and flat design; this project is perhaps the best
            glimpse of my most valuable assets and strengths as a designer."""],
        images=[
            ("tshirt.jpg", "T-shirt printed with the “Help a bud see the light” campaign mark"),
            ("hat.jpg", "Cap with the campaign mark"),
            ("coolie.jpg", "Can cooler with the campaign mark", None, "narrow"),
            ("brocure.jpg", "Campaign brochure", None, "framed"),
        ],
    ),
    dict(
        slug="backtocampus", title="Back to Campus", kind="identity", thumb=2,
        summary="Campaign identity for Carleton College",
        text=["""Carleton College (based in Northfield, Minnesota) tasked me with creating a creative campaign that
            encouraged students to wear masks, wash their hands frequently, and help stop the spread of COVID-19 as
            they traveled back onto campus for the fall semester of 2020."""],
        images=[
            ("backtocampus1.jpg", "Back to Campus poster of a student wearing a mask"),
            ("backtocampus2.jpg", "Second Back to Campus poster"),
        ],
    ),
    dict(
        slug="pandemicsignage", title="Pandemic Signage", kind="identity", thumb=3,
        summary="Campus signage for Carleton College",
        text=["""As the COVID-19 pandemic started sweeping the US and especially Minnesota, Carleton College (based
            in Northfield, Minnesota) wanted to make sure rules and regulations would be followed by including
            helpful reminders to staff and students around campus. I was tasked with designing signage that was
            engaging, simplistic, and easy to follow."""],
        images=[("covidsignage1.jpg", "Blue and yellow campus signs about distancing, masks and posted signage")],
        signs=[
            ("covidsignage/enterhere.jpg", "“Enter here” sign"),
            ("covidsignage/exithere.jpg", "“Exit here” sign"),
            ("covidsignage/maintaindistance1.jpg", "“Maintain distance” sign"),
            ("covidsignage/maskup1.jpg", "“Mask up” sign"),
            ("covidsignage/occupancy.jpg", "Room occupancy sign"),
            ("covidsignage/sithere2.jpg", "“Sit here” sign"),
            ("covidsignage/stayright.jpg", "“Stay right” sign"),
            ("covidsignage/waithere1.jpg", "“Wait here” sign"),
        ],
    ),
    dict(
        slug="highway61", title="Highway 61 Film Festival", kind="identity", thumb=4,
        summary="Logo and identity redesign",
        text=["""The Highway 61 Film Festival is an annual film festival held every mid-October in Pine City,
            Minnesota. The festival was created as an annual event in 2011 to show movies representing excellence in
            film-making, particularly those rare independent films and documentaries by both noted and new
            filmmakers, that do not receive mainstream distribution. I was tasked to recreate their existing logo
            and apply it to several communication systems such as a letterhead, movie ticket, and business cards."""],
        images=[
            ("highway61_4.jpg", "Highway 61 Film Festival logo"),
            ("highway61.jpg", "Festival stationery"),
            ("highway61_2.jpg", "Festival business cards and letterhead"),
            ("highway61_3.jpg", "Festival movie ticket"),
        ],
    ),
    dict(
        slug="ttlp", title="Through The Lens", kind="identity", thumb=5,
        summary="Logo and identity redesign",
        text=["""I was asked by a local photography studio to update their logo and communication systems (such as
            their letterhead, business cards, etc.). Their old logo looked very unprofessional and was very hard to
            read. My goal on this project was to add a sense of “motion” to the logo as their name represents a
            sense of movement in the form of light. I also wanted to simplify the old logo as the antique box camera
            of the old logo overwhelmed its viewers. I took away the illegible cursive font from the old logo and
            updated it to something much more modern."""],
        images=[
            ("throughthelens.jpg", "Through The Lens logo"),
            ("ttlcards.jpg", "Through The Lens business cards"),
        ],
    ),
    dict(
        slug="hooplajunk", title="Hoopla Junk", kind="identity", thumb=16,
        summary="Logo and identity redesign",
        text=["""During my time at college at the University of Minnesota Twin Cities, I worked directly with a
            small family business named Hoopla Junk. They had occasional barn sales before discovering a brick and
            mortar location in a nearby town. Not only did I design their logo and identity, but I also commissioned
            a wooden sign that was to be displayed right outside of their window. Coasters were also created to sell
            to customers using the same logo."""],
        images=[
            ("hooplajunk/hooplajunklogo.jpg", "Hoopla Junk logo"),
            ("hooplajunk/signinprogress1.jpg", "The wooden shop sign in progress"),
            ("hooplajunk/signinprogress2.jpg", "The wooden shop sign in progress, second stage"),
            ("hooplajunk/signinprogress3.jpg", "The wooden shop sign in progress, third stage"),
            ("hooplajunk/finishedsign.jpg", "The finished Hoopla Junk sign"),
            ("hooplajunk/coasters.jpg", "Coasters with the Hoopla Junk logo"),
        ],
    ),
    dict(
        slug="lotf", title="Lord of the Flies", kind="books", thumb=6,
        summary="Book cover design",
        text=["""Lord of the Flies is one of my favorite novels. I was tasked to come up with a new cover identity
            for the book. The book is very cut-throat and yet mysterious, so I wanted to make a simplistic design
            that illustrated those themes. I created a book cover, a poster, and a bookmark."""],
        images=[
            ("lotf1.jpg", "Lord of the Flies book cover"),
            ("lotf2.jpg", "Lord of the Flies poster and bookmark"),
        ],
    ),
    dict(
        slug="nextmorning", title="The Next Morning", kind="print", thumb=7,
        summary="Screen print",
        text=["""This is a screen print I helped typeset, design, and print. The text is an excerpt from the
            autobiography “The Secret Life of Salvador Dalí” written by the famous painter himself. In this portion
            of the text, a presumably non-sober Dalí is describing hallucinations he was having."""],
        images=[
            ("nextmorning.jpg", "“The Next Morning” screen print", None, "narrow"),
            ("nextmorning2.jpg", "Detail of the screen print", None, "narrow"),
        ],
    ),
    dict(
        slug="youtube", title="The Social Assets of YouTube", kind="books", thumb=8,
        summary="Senior thesis book",
        text=["""This was my senior thesis project made during the fall semester of 2014 at the University of
            Minnesota Twin Cities. It took the form of an educational booklet explaining how YouTube offers
            organizations, businesses, websites, and content creators the assets needed to either flourish or fail
            socially. The website has drastically changed the lives of many businesses, organizations, and content
            creators. It has helped other websites become successful, while also leading others to their dissolution
            and demise. I really wanted the book to be used by any small businesses or anybody else wanting to get
            started on the site. I both wrote and designed the book.""",
            """<a href="assets/img/Noah_Jensen_Youtube_Book.pdf">Download the book as a PDF</a>."""],
        images=[
            ("youtubebook-1.jpg", "Front cover of the printed book", "The front cover of the printed book."),
            ("youtubebook-2.jpg", "Table of contents spread",
             "The book’s table of contents. I wanted to keep it very clean and easy to understand."),
            ("youtubebook-3.jpg", "An inside spread", "An example of how each of the pages is laid out."),
            ("youtubebook-4.jpg", "A full-page graphic from the book",
             "Perhaps my favorite graphic in the book. It perfectly summarizes this chapter."),
            ("youtubebook-5.jpg", "Front and back covers", "The design of both the front and back covers."),
        ],
    ),
    dict(
        slug="alumninetworkwireframes", title="Alumni Network", kind="web", thumb=9,
        summary="Website design for Carleton College",
        text=["""In my role as a front-end web designer and developer for Carleton College (based in Northfield,
            Minnesota), I was tasked with redesigning several key existing websites and portals. Perhaps the best
            example of this was the college’s existing alumni network website. I created several iterations of
            wireframes and mockups to re-envision the overall design before landing on the design that you see at
            the bottom of this page. The new design was much more modern and simplistic while still following all of
            the guidelines set into place by ADA standards."""],
        images=[
            ("alumninetworkwireframes1.jpg", "Wireframe of the alumni network home page", None, "framed"),
            ("alumninetworkwireframes2.jpg", "Full-page mockup of the redesigned alumni network site",
             "The final design. Scroll inside the frame to see the whole page.", "tall"),
        ],
    ),
    dict(
        slug="align", title="Align", kind="identity", thumb=10,
        summary="Event identity for the Apparel Design Fashion Show",
        text=["""The 46th Annual Apparel Design Fashion Show was a College of Design event which showcased
            undergraduate Apparel Design majors’ work. “Align” was chosen as the show name and theme to represent
            the culmination of the class’ education and togetherness. The Apparel Design undergrads were interested
            in a delicate, minimal, and typographic identity design for the show. I decided to design my poster to
            reflect gradating monochromatic pattern paths. The collateral materials designed for this project
            included a poster, lookbook, and postcard."""],
        images=[
            ("alignposter.jpg", "Align fashion show poster"),
            ("alignpostcard.jpg", "Align fashion show postcard"),
        ],
    ),
    dict(
        slug="vera", title="Signed by Vera", kind="identity", thumb=11,
        summary="Exhibition identity",
        text=["""Signed by Vera was a museum display at the Goldstein Museum in St. Paul, Minnesota that showcased
            the scarf collection of famous designer Vera Neumann. I wanted this design to not become so cluttered
            with unnecessary elements; Vera’s intricately designed scarves should take top priority and so this
            campaign was designed with simplicity in mind. I designed a poster, a banner, and a postcard to
            advertise for the collection."""],
        images=[("veraposter.jpg", "Signed by Vera exhibition poster")],
    ),
    dict(
        slug="gsandbv", title="Gill Sans & Baskerville", kind="books", thumb=12,
        summary="Type specimens",
        text=["""One of my favorite categories of graphic design is typography. I was tasked to design and create
            type specimens for both Gill Sans and Baskerville. I took into consideration the time period in which
            both of these typefaces were created; that inspiration can be seen in these designs."""],
        images=[
            ("gillsans.jpg", "Gill Sans type specimen"),
            ("baskerville.jpg", "Baskerville type specimen", None, "framed"),
        ],
    ),
    dict(
        slug="fromwithin", title="They Came From Within", kind="print", thumb=13,
        summary="Screen print and poster design",
        text=["""It’s perhaps no surprise that I am obsessed with movie poster designs and movies in general (you
            can read more on my <a href="about.html">about page</a>). My favorite genre of older movies is horror. I
            love the use of silhouettes and costumes and how they portrayed dread and panic. It was from these types
            of early movies that I had the inspiration to design my fictitious horror movie “They Came From Within.”
            This was screen printed onto a poster and t-shirts."""],
        images=[
            ("fromwithin.jpg", "“They Came From Within” poster"),
            ("fromwithin2.jpg", "“They Came From Within” printed on a t-shirt"),
        ],
    ),
    dict(
        slug="thriftyvideo", title="Thrifty Video", kind="web", thumb=14,
        summary="Senior thesis website",
        text=["""ThriftyVideo.com was a website I designed and coded as part of my senior thesis project. I
            created it to give tips and tricks to new users unfamiliar with uploading or managing videos on YouTube.
            Although I no longer have the domain registered, you can still
            <a href="assets/thriftyvideo/index.html">visit the archived Thrifty Video site</a>."""],
        images=[("thriftyvideo.jpg", "Thrifty Video home page", None, "link:assets/thriftyvideo/index.html")],
    ),
    dict(
        slug="frozone", title="Frozone Frozen Yogurt", kind="identity", thumb=15,
        summary="Packaging design",
        text=["""Frozone frozen yogurt is a fictitious product that I designed the logo and packaging for. I
            decided to design the point of sale display and any advertisements with a space theme as the sales
            slogan for this product was “out of this world.” I designed a total of three flavors: blueberry,
            strawberry, and chocolate."""],
        images=[
            ("frozone4.jpg", "Frozone frozen yogurt packaging"),
            ("frozone2.jpg", "Frozone tub, second flavor"),
            ("frozone1.jpg", "Frozone tub, third flavor"),
            ("frozone3.jpg", "Frozone point of sale display"),
        ],
    ),
]

# ------------------------------------------------------------------- templates

try:
    from PIL import Image
except ImportError:  # sizes are a nicety, not a requirement
    Image = None


def size_attrs(src):
    if Image is None:
        return ""
    try:
        with Image.open(ROOT / src) as im:
            return f' width="{im.width}" height="{im.height}"'
    except OSError:
        return ""


def img(src, alt, lazy=True):
    loading = ' loading="lazy" decoding="async"' if lazy else ""
    return f'<img src="{src}" alt="{escape(alt, quote=True)}"{size_attrs(src)}{loading}>'


def clean(text):
    return " ".join(text.split())


def page(filename, title, body, description=DESCRIPTION, current=None, image="assets/img/work.jpg"):
    def nav_link(label, href, key):
        mark = ' aria-current="page"' if key == current else ""
        return f'<li><a href="{href}"{mark}>{label}</a></li>'

    url = DOMAIN + "/" + ("" if filename == "index.html" else filename)
    links = "".join(f'<li><a href="{h}">{l}</a></li>' for l, h in LINKS)
    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description, quote=True)}">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(title, quote=True)}">
  <meta property="og:description" content="{escape(description, quote=True)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{DOMAIN}/{image}">
  <link rel="icon" href="assets/ico/favicon.ico">
  <link rel="preload" href="assets/fonts/big-shoulders-display-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="assets/css/site.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="masthead">
    <div class="wrap">
      <a class="masthead-logo" href="index.html"><img src="assets/img/logov2.svg" alt="{NAME}, home" width="431" height="36"></a>
      <nav aria-label="Main">
        <ul class="nav">
          {nav_link("Work", "index.html#work", "work")}
          {nav_link("Reel", "index.html#reel", "reel")}
          {nav_link("About", "about.html", "about")}
          <li><a href="{RESUME}">Résumé</a></li>
          {nav_link("Contact", "contact.html", "contact")}
        </ul>
      </nav>
    </div>
  </header>
  <main id="main">
{body}
  </main>
  <footer class="footer">
    <div class="wrap">
      <img src="assets/img/logo.svg" alt="{NAME}" width="370" height="122" loading="lazy">
      <p>{BRAND}, {PLACE}<br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <ul>{links}</ul>
    </div>
  </footer>
  <script src="assets/js/site.js" defer></script>
</body>
</html>
"""
    (ROOT / filename).write_text(html, encoding="utf-8")


def tile(p):
    kind = dict(KINDS)[p["kind"]]
    thumb = f'{P}thumbnails/thumbnail{p["thumb"]}.jpg'
    return f"""        <li data-kind="{p['kind']}">
          <a class="tile" href="{p['slug']}.html">
            <span class="tile-img">{img(thumb, "")}</span>
            <span class="tile-title">{escape(p['title'])}</span>
            <span class="tile-kind">{escape(p['summary'])}</span>
          </a>
        </li>"""


def build_home():
    filters = "".join(
        f'<button type="button" data-filter="{k}" aria-pressed="false">{label}</button>' for k, label in KINDS
    )
    tiles = "\n".join(tile(p) for p in PROJECTS)
    body = f"""    <section class="intro" id="reel">
      <div class="wrap">
        <div class="intro-head">
          <h1>Video, design and the odd movie poster.</h1>
          <p>I’m Noah Jensen, a videographer and graphic designer in {PLACE}. Start with the reel, then see the design work below.</p>
        </div>
        <div class="reel">
          <a class="reel-card" href="{REEL_URL}" data-reel="{REEL_ID}">
            <span class="reel-title"><img src="assets/img/logo.svg" alt="" width="370" height="122"></span>
            <span class="reel-play">
              <span class="reel-play-icon"><svg viewBox="0 0 10 12" aria-hidden="true"><path d="M0 0l10 6-10 6z"/></svg></span>
              Play the demo reel
            </span>
          </a>
        </div>
        <p class="billing">{BRAND} <small>presents the work of</small> {NAME} <small>in</small> video production <small>and</small> editing <small>with</small> motion graphics <small>and</small> live A/V <small>also</small> graphic design <small>and</small> front-end web <small>made in</small> {PLACE}</p>
      </div>
    </section>

    <section class="section section-white" id="work">
      <div class="wrap">
        <div class="section-head">
          <h2>Design work</h2>
          <div class="filters" data-filters hidden role="group" aria-label="Show projects by type">
            <button type="button" data-filter="all" aria-pressed="true">All</button>{filters}
          </div>
        </div>
        <ul class="grid">
{tiles}
        </ul>
      </div>
    </section>

    <section class="section">
      <div class="wrap about">
        {img("assets/img/about.jpg", "Noah Jensen")}
        <div>
          <h2>Hello, I’m Noah.</h2>
          <p>I run {BRAND}, where I produce, shoot and edit short films, wedding films and promotional videos for small businesses. Before that I spent years designing identities, books and websites, and I still do.</p>
          <div class="buttons">
            <a class="button" href="about.html">Read more about me</a>
            <a class="button button-plain" href="contact.html">Get in touch</a>
          </div>
        </div>
      </div>
    </section>"""
    page("index.html", f"{NAME}, videographer and graphic designer", body, current=None)


def figure(entry):
    src, alt = P + entry[0], entry[1]
    caption = entry[2] if len(entry) > 2 else None
    layout = entry[3] if len(entry) > 3 else ""
    picture = img(src, alt)
    classes = ""
    if layout.startswith("link:"):
        picture = f'<a href="{layout[5:]}">{picture}</a>'
    elif layout == "tall":
        picture = f'<div class="tall" tabindex="0" role="group" aria-label="{escape(alt, quote=True)}, scrollable">{picture}</div>'
    elif layout:
        classes = f' class="{layout}"'
    cap = f"\n          <figcaption>{caption}</figcaption>" if caption else ""
    return f"""        <figure{classes}>
          {picture}{cap}
        </figure>"""


def build_project(i, p):
    prev, nxt = PROJECTS[i - 1], PROJECTS[(i + 1) % len(PROJECTS)]
    text = "\n".join(f"          <p>{clean(t)}</p>" for t in p["text"])
    figures = "\n".join(figure(e) for e in p["images"])
    signs = ""
    if p.get("signs"):
        items = "\n".join(f"          {img(P + s, a)}" for s, a in p["signs"])
        signs = f'\n        <div class="signs">\n{items}\n        </div>'
    body = f"""    <article>
      <header class="page-head">
        <div class="wrap">
          <a class="back" href="index.html#work">All design work</a>
          <h1>{escape(p['title'])}</h1>
          <p class="kind">{escape(p['summary'])}</p>
        </div>
      </header>
      <div class="wrap project-body">
        <div class="prose">
{text}
        </div>
{figures}{signs}
      </div>
    </article>
    <nav class="pager" aria-label="More projects">
      <div class="wrap">
        <a href="{prev['slug']}.html"><span>Previous project</span><strong>{escape(prev['title'])}</strong></a>
        <a class="next" href="{nxt['slug']}.html"><span>Next project</span><strong>{escape(nxt['title'])}</strong></a>
      </div>
    </nav>"""
    first = clean(p["text"][0])
    description = f"{p['title']}: {p['summary'][0].lower() + p['summary'][1:]}, by {NAME}."
    page(f"{p['slug']}.html", f"{p['title']} | {NAME}", body, description=description,
         image=f"{P}thumbnails/thumbnail{p['thumb']}.jpg")
    return first


def build_about():
    body = f"""    <header class="page-head">
      <div class="wrap">
        <h1>About me</h1>
      </div>
    </header>
    <div class="wrap about" style="align-items:start">
      {img("assets/img/about.jpg", "Noah Jensen", lazy=False)}
      <div class="prose">
        <p>Hello there! My name is Noah Jensen and I’m a videographer and graphic designer from the {PLACE} area. I run {BRAND}, where I produce, direct and edit short films, promotional videos and live event content, and film weddings and branded media for small business clients.</p>
        <p>I’m a graduate of the University of Minnesota Twin Cities with a bachelor of fine arts in graphic design, and of Century College with an associate degree in narrative video production. <a href="{RESUME}">Feel free to check out my résumé</a> or <a href="https://www.linkedin.com/in/noahjensen">follow me on LinkedIn</a>.</p>
        <p>I’ve had an interest in artistic expression for as long as I can remember. Growing up, my passion was always related to film. The designs of movie posters often influenced my decision to go see that particular film. It wasn’t until college that I discovered my interest in graphic design and front-end development. How could something as simple as a movie poster influence a customer’s mind about which movie to see? It’s thoughts such as these that helped me think more broadly about graphic design as a whole and its impact on society. Without design and those seeking to further its purpose, life would be a drastically different story. I will always seek to improve the quality of graphic design, whether that involves me sketching, drawing, printing, or designing on my computer.</p>
        <p>Thank you,<br>Noah Jensen</p>
      </div>
    </div>
    <section class="section">
      <div class="wrap columns">
        <div>
          <h2>Experience</h2>
          <ul class="history">
            <li><span class="when">2022 to now</span><div><strong>{BRAND}</strong><span class="role">Independent filmmaker and founder</span></div></li>
            <li><span class="when">2025 to now</span><div><strong>New Life Academy</strong><span class="role">Audio and video technician</span></div></li>
            <li><span class="when">2025 to now</span><div><strong>Hoopla Junk</strong><span class="role">Videographer and media expert</span></div></li>
            <li><span class="when">2023 to now</span><div><strong>Century College and private</strong><span class="role">Student tutor in media, design and technology</span></div></li>
            <li><span class="when">2021 to 2022</span><div><strong>Carleton College</strong><span class="role">Front-end web designer</span></div></li>
            <li><span class="when">2019 to 2020</span><div><strong>Team SI</strong><span class="role">Front-end web developer</span></div></li>
            <li><span class="when">2016 to 2019</span><div><strong>Apptegy</strong><span class="role">Graphic designer and front-end developer</span></div></li>
          </ul>
        </div>
        <div>
          <h2>Education and tools</h2>
          <ul class="history">
            <li><span class="when">2024</span><div><strong>Century College</strong><span class="role">A.A.S. in narrative video production</span></div></li>
            <li><span class="when">2015</span><div><strong>University of Minnesota</strong><span class="role">B.F.A. in graphic design</span></div></li>
            <li><span class="when">Creative</span><div>Video production, editing, motion graphics, live A/V</div></li>
            <li><span class="when">Technical</span><div>Adobe Creative Cloud, Final Cut Pro, HTML, CSS and JavaScript, CMS management</div></li>
          </ul>
          <div class="buttons">
            <a class="button" href="{RESUME}">Open my résumé (PDF)</a>
            <a class="button button-plain" href="index.html#reel">Watch the reel</a>
          </div>
        </div>
      </div>
    </section>"""
    page("about.html", f"About | {NAME}", body, current="about", image="assets/img/about.jpg",
         description=f"About {NAME}, a videographer and graphic designer in {PLACE} and founder of {BRAND}.")


def build_contact():
    links = "".join(f'<li><a href="{h}">{l}</a></li>' for l, h in LINKS)
    body = f"""    <header class="page-head">
      <div class="wrap">
        <h1>Get in touch</h1>
        <p class="kind">For video, design or tutoring, email is the quickest way to reach me.</p>
      </div>
    </header>
    <section class="wrap" style="padding-bottom:clamp(3rem,8vw,6rem)">
      <a class="contact-email" href="mailto:{EMAIL}">{EMAIL}</a>
      <ul class="links">{links}</ul>
      <div class="buttons">
        <a class="button" href="{RESUME}">Open my résumé (PDF)</a>
        <a class="button button-plain" href="index.html#reel">Watch the reel</a>
      </div>
    </section>"""
    page("contact.html", f"Contact | {NAME}", body, current="contact",
         description=f"Contact {NAME} at {BRAND} about video, design or tutoring.")


def main():
    build_home()
    for i, p in enumerate(PROJECTS):
        build_project(i, p)
    build_about()
    build_contact()
    print(f"Built {len(PROJECTS) + 3} pages.")


if __name__ == "__main__":
    main()

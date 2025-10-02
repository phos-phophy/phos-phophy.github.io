AUTHOR = "Artem Kudisov"
SITENAME = "ArtemIs&nbsp;🏛️"
SITESUBTITLE = "The Blog of Artem Kudisov"
SITEURL = ""

PATH = "content"
OUTPUT_PATH = "docs"

TIMEZONE = "Europe/Moscow"

DEFAULT_LANG = "en"

GITHUB_URL = "https://github.com/phos-phophy"

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

MENUITEMS = (
    ("Home", f"{SITEURL}/"),
    ("About", f"{SITEURL}/about#about"),
    ("Contact", f"{SITEURL}/about#contact"),
)
DISPLAY_PAGES_ON_MENU = True

STATIC_PATHS = ["extra"]
EXTRA_PATH_METADATA = {
    "extra/favicon.ico": {"path": "favicon.ico"},
}

# Social widget
SOCIAL = (
    ("github", "https://github.com/phos-phophy"),
    ("linkedin", "https://www.linkedin.com/in/kudisov-artem"),
    ("email", "dark.artbeam@gmail.com"),
)

DEFAULT_PAGINATION = 10
PYGMENTS_RST_OPTIONS = {"linenos": "table"}

# Uncomment following line if you want document-relative URLs when developing
# RELATIVE_URLS = True
DELETE_OUTPUT_DIRECTORY = True

# Set theme
THEME = "./pelican-hyde"

# Theme's settings
COLOR_THEME = "0d"
FONT_ACADEMICONS = True
BIO = "Random thoughts of curious guy"
FOOTER_TEXT = "Feel free to contact 😉"

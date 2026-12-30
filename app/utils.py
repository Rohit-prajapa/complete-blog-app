import re
import markdown
import bleach
from slugify import slugify
from markupsafe import Markup

ALLOWED_TAGS = [
    'a', 'abbr', 'acronym', 'b', 'blockquote', 'br', 'cite', 'code',
    'del', 'div', 'em', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'hr',
    'i', 'img', 'ins', 'li', 'ol', 'p', 'pre', 'q', 's', 'section',
    'span', 'strong', 'sub', 'sup', 'table', 'tbody', 'td', 'th',
    'thead', 'tr', 'ul',
]
ALLOWED_ATTRS = {
    '*':   ['class', 'id'],
    'a':   ['href', 'title', 'rel'],
    'img': ['src', 'alt', 'title', 'width', 'height'],
    'th':  ['scope'],
    'td':  ['colspan', 'rowspan'],
}


def render_markdown(text: str) -> str:
    """Convert Markdown to sanitised HTML."""
    html = markdown.markdown(
        text,
        extensions=['fenced_code', 'tables', 'nl2br', 'codehilite', 'toc', 'attr_list'],
        extension_configs={
            'codehilite': {'css_class': 'highlight', 'guess_lang': False},
        },
    )
    clean = bleach.clean(html, tags=ALLOWED_TAGS, attributes=ALLOWED_ATTRS)
    return clean


def make_slug(title: str) -> str:
    return slugify(title, max_length=200)


def register_filters(app):
    @app.template_filter('markdown')
    def markdown_filter(text):
        return Markup(render_markdown(text or ''))

    @app.template_filter('truncate_words')
    def truncate_words_filter(text, num=30):
        words = (text or '').split()
        if len(words) <= num:
            return text
        return ' '.join(words[:num]) + '…'

    @app.template_filter('strip_md')
    def strip_md_filter(text):
        """Strip Markdown syntax for plain-text excerpts."""
        html = markdown.markdown(text or '')
        return re.sub(r'<[^>]+>', '', html)

    @app.template_filter('format_date')
    def format_date_filter(dt, fmt='%B %d, %Y'):
        return dt.strftime(fmt) if dt else ''

"""Seed the database with sample posts for demonstration."""
from app import create_app, db
from app.models import Post, Category, Tag
from app.utils import make_slug, render_markdown
from datetime import datetime, timezone, timedelta

SAMPLE_POSTS = [
    {
        "title": "Getting Started with Flask: A Complete Guide",
        "summary": "Learn how to build production-ready web applications with Python Flask from scratch.",
        "category": "Technology",
        "tags": ["python", "flask", "web-development", "backend"],
        "featured": True,
        "cover_image": "https://images.unsplash.com/photo-1555066931-4365d14bab8c?w=1200&auto=format&fit=crop",
        "content": """## Introduction

Flask is a lightweight yet powerful web framework for Python. Unlike Django, Flask gives you the flexibility to structure your application exactly how you want.

## Why Flask?

- **Minimal & flexible** — only what you need, nothing more
- **Extensible** — hundreds of extensions for any feature
- **Pythonic** — clean, readable code
- **Great documentation** — well-maintained and comprehensive

## Your First Flask App

```python
from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return 'Hello, World!'

if __name__ == '__main__':
    app.run(debug=True)
```

## Project Structure

A well-organised Flask project looks like this:

```
my_app/
├── app/
│   ├── __init__.py      # Application factory
│   ├── models/          # Database models
│   ├── routes/          # Blueprints
│   ├── templates/       # Jinja2 templates
│   └── static/          # CSS, JS, images
├── run.py
└── requirements.txt
```

## Templates with Jinja2

Flask uses Jinja2 for templating:

```html
<!DOCTYPE html>
<html>
  <body>
    <h1>{{ title }}</h1>
    {% for post in posts %}
      <article>{{ post.title }}</article>
    {% endfor %}
  </body>
</html>
```

## Database with SQLAlchemy

```python
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Post(db.Model):
    id      = db.Column(db.Integer, primary_key=True)
    title   = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
```

## Conclusion

Flask is an excellent choice for both small APIs and large web applications. Its simplicity doesn't sacrifice power — with the right extensions, you can build anything.

> Start small, iterate fast, and let Flask grow with your project.
""",
    },
    {
        "title": "The Art of Responsive Design with CSS Grid",
        "summary": "Master CSS Grid to create stunning layouts that work beautifully on any device.",
        "category": "Design",
        "tags": ["css", "responsive", "grid", "frontend"],
        "featured": False,
        "cover_image": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=1200&auto=format&fit=crop",
        "content": """## What is CSS Grid?

CSS Grid is a two-dimensional layout system that lets you control both rows **and** columns simultaneously.

## Basic Grid Setup

```css
.container {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}
```

## Responsive Grids

The magic of `auto-fill` and `minmax`:

```css
.posts-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 24px;
}
```

This single rule creates a responsive grid with **no media queries**.

## Named Grid Areas

```css
.layout {
  display: grid;
  grid-template-areas:
    "header header"
    "sidebar main"
    "footer footer";
  grid-template-columns: 280px 1fr;
}

.header  { grid-area: header; }
.sidebar { grid-area: sidebar; }
.main    { grid-area: main; }
.footer  { grid-area: footer; }
```

## Real-world Example

Here's a blog layout using Grid:

| Area | Column span | Behaviour |
|------|-------------|-----------|
| Hero | Full width | Featured post |
| Posts | 2/3 width | Article cards |
| Sidebar | 1/3 width | Sticky widgets |
| Footer | Full width | Links & info |

## Tips

1. Use `fr` units for flexible columns
2. `gap` replaces margin hacks
3. `grid-template-areas` for readable layouts
4. Combine with Flexbox for components inside grid cells
""",
    },
    {
        "title": "10 Habits That Will Transform Your Productivity",
        "summary": "Simple, science-backed habits that high performers swear by — and how to build them.",
        "category": "Lifestyle",
        "tags": ["productivity", "habits", "self-improvement"],
        "featured": False,
        "cover_image": "https://images.unsplash.com/photo-1484480974693-6ca0a78fb36b?w=1200&auto=format&fit=crop",
        "content": """## Why Habits Matter

Your habits shape who you are. Research shows that roughly **40% of our daily actions** are habitual — not conscious decisions. Optimising them is the highest-leverage work you can do.

## The 10 Habits

### 1. Start with a Morning Routine
Anchor your day with consistent morning rituals before checking your phone.

### 2. Time-Block Your Calendar
Every important task deserves a slot on your calendar — not just a spot on a list.

### 3. Single-tasking
Multitasking is a myth. Deep work happens one focus at a time.

### 4. The Two-Minute Rule
If a task takes less than two minutes, do it immediately.

### 5. Weekly Reviews
Spend 30 minutes every Sunday reviewing what worked and planning the next week.

### 6. Digital Minimalism
Ruthlessly prune notifications. Your attention is your most valuable asset.

### 7. Exercise Before Cognitive Work
Physical movement primes the brain for focused thinking.

### 8. Environment Design
Make good habits easier and bad habits harder by changing your physical environment.

### 9. Sleep as a Superpower
Eight hours of quality sleep improves every cognitive metric — creativity, memory, decision-making.

### 10. Celebrate Small Wins
The reward centre of your brain can't distinguish big from small victories. Use this.

## Building a New Habit

> "You do not rise to the level of your goals. You fall to the level of your systems." — James Clear

The habit loop:
1. **Cue** — Trigger the behaviour
2. **Craving** — Motivation or desire
3. **Response** — The actual habit
4. **Reward** — Satisfies the craving
""",
    },
    {
        "title": "Exploring the Hidden Gems of Southeast Asia",
        "summary": "Beyond Bangkok and Bali — a journey through lesser-known corners of Southeast Asia.",
        "category": "Travel",
        "tags": ["travel", "southeast-asia", "adventure", "photography"],
        "featured": False,
        "cover_image": "https://images.unsplash.com/photo-1528181304800-259b08848526?w=1200&auto=format&fit=crop",
        "content": """## Beyond the Tourist Trail

Southeast Asia is famous for its iconic destinations — but venture off the beaten path and you'll discover places that feel like they belong to another century.

## Kampot, Cambodia

Nestled beside a sleepy river with views of Bokor Mountain, Kampot is known for:

- **Kampot pepper** — the world's finest, grown on colonial-era plantations
- Crumbling French colonial architecture
- Fireflies dancing on the river at dusk
- Absolutely zero crowds

## Hsipaw, Myanmar

A four-hour train ride on the famous Gokteik Viaduct brings you to this charming market town. Local guesthouses arrange treks to Shan hill-tribe villages where tourism hasn't yet changed the culture.

## Phong Nha, Vietnam

Home to the world's largest cave system, including **Son Doong Cave** — so large it has its own weather system. The town itself is a haven of riverside restaurants and friendly locals.

## Kampung Kuantan, Malaysia

> "We arrived by boat in complete darkness. Then, all at once, the mangroves burst into light — thousands of fireflies, blinking in perfect synchrony."

This firefly sanctuary near Kuala Selangor is one of Asia's last remaining synchronous firefly habitats.

## Practical Tips

| Destination | Best Time | Budget/Day |
|-------------|-----------|------------|
| Kampot      | Nov–Apr   | $25–40 |
| Hsipaw      | Oct–Mar   | $20–35 |
| Phong Nha   | Feb–Aug   | $30–50 |
| Kuantan     | Year-round | $40–60 |
""",
    },
    {
        "title": "The James Webb Space Telescope: A Year of Wonders",
        "summary": "What we've learned from JWST's first year of science, and what comes next.",
        "category": "Science",
        "tags": ["space", "astronomy", "jwst", "science"],
        "featured": False,
        "cover_image": "https://images.unsplash.com/photo-1462331940025-496dfbfc7564?w=1200&auto=format&fit=crop",
        "content": """## The Most Powerful Eye in the Universe

Launched on Christmas Day 2021, the James Webb Space Telescope is the largest, most complex, and most powerful space telescope ever built. After a perfect deployment, it has been rewriting our understanding of the cosmos.

## Key Discoveries

### Deepest Infrared View of the Universe
JWST's first deep-field image captured thousands of galaxies — some appearing as they were **just 600 million years after the Big Bang**.

### Atmospheric Analysis of Exoplanets
The telescope detected carbon dioxide in the atmosphere of exoplanet **WASP-39b** — the first unambiguous detection of CO₂ on a planet outside our solar system.

### Stellar Nurseries in New Detail
The *Carina Nebula* image revealed hundreds of previously hidden young stars, pushing back our understanding of star formation.

### Stephan's Quintet
A multi-wavelength mosaic of this galaxy cluster captured the largest JWST image to date, covering about one-fifth of the Moon's diameter.

## How JWST Sees Further

```
Hubble  → Visible & UV light  → 13.4 billion light-years
JWST    → Infrared light       → 13.8 billion light-years (near Big Bang)
```

Infrared light from the most distant galaxies is redshifted out of the visible spectrum. JWST's gold-plated hexagonal mirrors collect infrared with unprecedented sensitivity.

## What's Next

- **Life signatures on rocky exoplanets** — searching for water vapour and biosignatures
- **Early galaxy formation** — why are some early galaxies so unexpectedly massive?
- **Dark matter mapping** — using gravitational lensing

> "Webb is not just a telescope. It's a time machine." — NASA Administrator Bill Nelson
""",
    },
]


def seed():
    app = create_app()
    with app.app_context():
        # Ensure categories exist
        cat_map = {c.name: c for c in Category.query.all()}

        for i, data in enumerate(SAMPLE_POSTS):
            if Post.query.filter_by(slug=make_slug(data["title"])).first():
                print(f"  skip (exists): {data['title']}")
                continue

            cat = cat_map.get(data["category"])
            post = Post(
                title=data["title"],
                slug=make_slug(data["title"]),
                summary=data["summary"],
                content=data["content"],
                cover_image=data.get("cover_image"),
                published=True,
                featured=data.get("featured", False),
                category_id=cat.id if cat else None,
                read_time=Post.calculate_read_time(data["content"]),
                views=20 + i * 17,
                created_at=datetime.now(timezone.utc) - timedelta(days=30 - i * 5),
                published_at=datetime.now(timezone.utc) - timedelta(days=30 - i * 5),
            )
            for tag_name in data.get("tags", []):
                slug = make_slug(tag_name)
                tag = Tag.query.filter_by(slug=slug).first()
                if not tag:
                    tag = Tag(name=tag_name, slug=slug)
                    db.session.add(tag)
                post.tags.append(tag)

            db.session.add(post)
            db.session.flush()   # get post.id before adding tags
            print(f"  created: {data['title']}")

        db.session.commit()
        print("Seeding complete.")


if __name__ == "__main__":
    seed()

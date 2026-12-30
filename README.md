# ✒ Inkwell — Modern Flask Blog

A production-quality blog application built with Python Flask, featuring a beautiful responsive UI, Markdown editing with live preview, dark/light mode, full-text search, categories, tags, and an admin dashboard.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Flask](https://img.shields.io/badge/Flask-3.x-green)
![SQLite](https://img.shields.io/badge/Database-SQLite-orange)
![License](https://img.shields.io/badge/License-MIT-purple)

---

## Features

| Feature | Details |
|---------|---------|
| **Post Management** | Create, edit, delete posts with rich Markdown |
| **Markdown Editor** | Toolbar + live split-pane preview |
| **Search** | Full-text search with live autocomplete dropdown |
| **Categories** | Colour-coded categories with post counts |
| **Tags** | Comma-separated tags with tag cloud and tag pages |
| **Post Detail** | Cover image, reading time, view counter, related posts |
| **Comments** | Public comment form with admin moderation |
| **Dark / Light Mode** | Persistent theme toggle, zero flash on load |
| **Admin Dashboard** | Stats, post/category/comment management |
| **Responsive UI** | Mobile-first, works on all screen sizes |
| **SEO Ready** | Semantic HTML, meta descriptions, slugs |

---

## Screenshots

The app is live at **http://localhost:5000** after running.

| Page | URL |
|------|-----|
| Home | `/` |
| Post detail | `/post/<slug>` |
| Search | `/search?q=...` |
| Category | `/category/<slug>` |
| Tag | `/tag/<slug>` |
| Admin dashboard | `/admin/` |
| New/edit post | `/admin/posts/new` |
| Categories | `/admin/categories` |
| Comments | `/admin/comments` |

---

## Quick Start

### 1. Clone / enter the project

```bash
cd blog-app
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

> **Note**: On systems with Python 3.12+ managed by the OS you may need:
> ```bash
> pip install -r requirements.txt --break-system-packages
> ```
> Or use a virtual environment (recommended):
> ```bash
> python3 -m venv venv
> source venv/bin/activate
> pip install -r requirements.txt
> ```

### 3. Configure environment

Copy `.env` and adjust if needed (defaults work out-of-the-box):

```bash
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///blog.db
FLASK_ENV=development
FLASK_DEBUG=1
```

### 4. Seed sample data (optional)

```bash
python3 seed.py
```

Adds 5 sample posts across all categories with tags.

### 5. Run

```bash
python3 run.py
```

Visit **http://localhost:5000**

---

## Project Structure

```
blog-app/
├── app/
│   ├── __init__.py          # Application factory
│   ├── forms.py             # WTForms definitions
│   ├── utils.py             # Markdown renderer, filters
│   ├── models/
│   │   ├── post.py          # Post model
│   │   ├── category.py      # Category model
│   │   ├── tag.py           # Tag model
│   │   └── comment.py       # Comment model
│   ├── routes/
│   │   ├── blog.py          # Public blog routes
│   │   ├── admin.py         # Admin panel routes
│   │   └── api.py           # JSON API (preview, autocomplete)
│   ├── static/
│   │   ├── css/main.css     # Full design system
│   │   └── js/main.js       # Theme, editor, search, modals
│   └── templates/
│       ├── base.html        # Base layout (navbar, footer)
│       ├── blog/            # Public pages
│       ├── admin/           # Admin pages
│       └── partials/        # Reusable macros
├── instance/
│   └── blog.db              # SQLite database (auto-created)
├── seed.py                  # Sample data seeder
├── run.py                   # Entry point
├── .env                     # Environment variables
└── requirements.txt
```

---

## Tech Stack

- **Backend**: Python 3.9+, Flask 3.x
- **Database**: SQLite via Flask-SQLAlchemy + Flask-Migrate
- **Forms**: Flask-WTF + WTForms
- **Markdown**: Python-Markdown + Bleach (sanitised HTML)
- **Slugs**: python-slugify
- **Frontend**: Custom CSS design system (CSS custom properties, no framework dependency)
- **Icons**: Font Awesome 6
- **Code highlighting**: highlight.js
- **Fonts**: Inter, Merriweather, JetBrains Mono (Google Fonts)

---

## Admin Panel

Navigate to **http://localhost:5000/admin/** for the full admin experience:

- **Dashboard** — overview stats, recent activity
- **Posts** — paginated table with publish/unpublish toggle, quick delete with confirmation
- **New/Edit Post** — split Markdown editor with toolbar and live preview tab
- **Categories** — manage with custom colour picker
- **Comments** — moderate reader comments

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/preview-markdown` | Render Markdown → HTML (used by editor) |
| `GET`  | `/api/search-autocomplete?q=...` | Live search suggestions (JSON) |

---

## Deployment Notes

For production:

1. Set `FLASK_DEBUG=0` and a strong `SECRET_KEY`
2. Use a WSGI server: `gunicorn run:app`
3. Serve static files via Nginx
4. Consider PostgreSQL by changing `DATABASE_URL`

---

## License

MIT — do whatever you like with this code.

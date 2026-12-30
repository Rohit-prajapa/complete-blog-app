"""Lightweight JSON API used by the Markdown live-preview and search autocomplete."""
from flask import Blueprint, request, jsonify
from app import csrf
from app.utils import render_markdown
from app.models import Post
from sqlalchemy import or_

api_bp = Blueprint('api', __name__)


@api_bp.route('/preview-markdown', methods=['POST'])
@csrf.exempt
def preview_markdown():
    data = request.get_json(silent=True) or {}
    text = data.get('text', '')
    return jsonify({'html': render_markdown(text)})


@api_bp.route('/search-autocomplete')
def search_autocomplete():
    q    = request.args.get('q', '').strip()
    results = []
    if len(q) >= 2:
        like  = f'%{q}%'
        posts = (Post.query
                 .filter(Post.published == True,
                         or_(Post.title.ilike(like), Post.summary.ilike(like)))
                 .limit(6).all())
        results = [{'title': p.title, 'slug': p.slug, 'summary': p.summary or ''} for p in posts]
    return jsonify(results)

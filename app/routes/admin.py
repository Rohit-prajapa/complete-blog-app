from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from app import db
from app.models import Post, Category, Tag, Comment
from app.forms import PostForm, CategoryForm
from app.utils import make_slug, render_markdown
from datetime import datetime, timezone

admin_bp = Blueprint('admin', __name__)


# ── Dashboard ────────────────────────────────────────────────────────────────

@admin_bp.route('/')
def dashboard():
    stats = {
        'total_posts':      Post.query.count(),
        'published_posts':  Post.query.filter_by(published=True).count(),
        'draft_posts':      Post.query.filter_by(published=False).count(),
        'total_views':      db.session.query(db.func.sum(Post.views)).scalar() or 0,
        'total_comments':   Comment.query.count(),
        'total_categories': Category.query.count(),
        'total_tags':       Tag.query.count(),
    }
    recent_posts    = Post.query.order_by(Post.created_at.desc()).limit(5).all()
    recent_comments = Comment.query.order_by(Comment.created_at.desc()).limit(5).all()
    popular_posts   = Post.query.filter_by(published=True).order_by(Post.views.desc()).limit(5).all()
    return render_template('admin/dashboard.html',
                           stats=stats,
                           recent_posts=recent_posts,
                           recent_comments=recent_comments,
                           popular_posts=popular_posts)


# ── Posts ─────────────────────────────────────────────────────────────────────

@admin_bp.route('/posts')
def posts():
    page  = request.args.get('page', 1, type=int)
    posts = Post.query.order_by(Post.created_at.desc()).paginate(page=page, per_page=10, error_out=False)
    return render_template('admin/posts.html', posts=posts)


@admin_bp.route('/posts/new', methods=['GET', 'POST'])
def new_post():
    form = PostForm()
    _populate_category_choices(form)
    if form.validate_on_submit():
        post = _save_post(Post(), form, is_new=True)
        flash(f'Post "{post.title}" created successfully!', 'success')
        return redirect(url_for('admin.posts'))
    return render_template('admin/post_form.html', form=form, post=None)


@admin_bp.route('/posts/<int:post_id>/edit', methods=['GET', 'POST'])
def edit_post(post_id):
    post = Post.query.get_or_404(post_id)
    form = PostForm(obj=post)
    _populate_category_choices(form)
    if request.method == 'GET':
        form.tags.data = ', '.join(post.tag_names)
        form.category_id.data = post.category_id or 0
    if form.validate_on_submit():
        post = _save_post(post, form, is_new=False)
        flash(f'Post "{post.title}" updated!', 'success')
        return redirect(url_for('admin.posts'))
    return render_template('admin/post_form.html', form=form, post=post)


@admin_bp.route('/posts/<int:post_id>/delete', methods=['POST'])
def delete_post(post_id):
    post = Post.query.get_or_404(post_id)
    title = post.title
    db.session.delete(post)
    db.session.commit()
    flash(f'Post "{title}" deleted.', 'info')
    return redirect(url_for('admin.posts'))


@admin_bp.route('/posts/<int:post_id>/toggle-publish', methods=['POST'])
def toggle_publish(post_id):
    post = Post.query.get_or_404(post_id)
    post.published = not post.published
    if post.published and not post.published_at:
        post.published_at = datetime.now(timezone.utc)
    db.session.commit()
    status = 'published' if post.published else 'unpublished'
    flash(f'"{post.title}" {status}.', 'success')
    return redirect(url_for('admin.posts'))


# ── Categories ────────────────────────────────────────────────────────────────

@admin_bp.route('/categories')
def categories():
    cats = Category.query.order_by(Category.name).all()
    form = CategoryForm()
    return render_template('admin/categories.html', categories=cats, form=form)


@admin_bp.route('/categories/new', methods=['POST'])
def new_category():
    form = CategoryForm()
    if form.validate_on_submit():
        slug = make_slug(form.name.data)
        if Category.query.filter_by(slug=slug).first():
            flash('A category with that name already exists.', 'danger')
        else:
            cat = Category(name=form.name.data, slug=slug, color=form.color.data or '#6366f1')
            db.session.add(cat)
            db.session.commit()
            flash(f'Category "{cat.name}" created!', 'success')
    return redirect(url_for('admin.categories'))


@admin_bp.route('/categories/<int:cat_id>/delete', methods=['POST'])
def delete_category(cat_id):
    cat = Category.query.get_or_404(cat_id)
    db.session.delete(cat)
    db.session.commit()
    flash(f'Category "{cat.name}" deleted.', 'info')
    return redirect(url_for('admin.categories'))


# ── Comments ──────────────────────────────────────────────────────────────────

@admin_bp.route('/comments')
def comments():
    page     = request.args.get('page', 1, type=int)
    comments = Comment.query.order_by(Comment.created_at.desc()).paginate(page=page, per_page=20, error_out=False)
    return render_template('admin/comments.html', comments=comments)


@admin_bp.route('/comments/<int:comment_id>/delete', methods=['POST'])
def delete_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)
    db.session.delete(comment)
    db.session.commit()
    flash('Comment deleted.', 'info')
    return redirect(url_for('admin.comments'))


# ── Helpers ───────────────────────────────────────────────────────────────────

def _populate_category_choices(form):
    cats = Category.query.order_by(Category.name).all()
    form.category_id.choices = [(0, '— No Category —')] + [(c.id, c.name) for c in cats]


def _save_post(post: Post, form: PostForm, is_new: bool) -> Post:
    post.title       = form.title.data
    post.summary     = form.summary.data
    post.content     = form.content.data
    post.cover_image = form.cover_image.data or None
    post.published   = form.published.data
    post.featured    = form.featured.data
    post.read_time   = Post.calculate_read_time(form.content.data)
    post.category_id = form.category_id.data if form.category_id.data != 0 else None

    if post.published and not post.published_at:
        post.published_at = datetime.now(timezone.utc)

    # Slug
    if is_new or not post.slug:
        base_slug = make_slug(form.title.data)
        slug      = base_slug
        counter   = 1
        while Post.query.filter(Post.slug == slug, Post.id != post.id).first():
            slug = f'{base_slug}-{counter}'
            counter += 1
        post.slug = slug

    # Tags
    post.tags.clear()
    raw_tags = [t.strip() for t in (form.tags.data or '').split(',') if t.strip()]
    for tag_name in raw_tags:
        tag_slug = make_slug(tag_name)
        tag_obj  = Tag.query.filter_by(slug=tag_slug).first()
        if not tag_obj:
            tag_obj = Tag(name=tag_name, slug=tag_slug)
            db.session.add(tag_obj)
        post.tags.append(tag_obj)

    if is_new:
        db.session.add(post)
    db.session.commit()
    return post

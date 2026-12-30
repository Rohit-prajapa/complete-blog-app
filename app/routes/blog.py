from flask import Blueprint, render_template, request, redirect, url_for, abort, flash
from app import db
from app.models import Post, Category, Tag, Comment
from app.forms import CommentForm, SearchForm
from sqlalchemy import or_

blog_bp = Blueprint('blog', __name__)


@blog_bp.route('/')
def index():
    page     = request.args.get('page', 1, type=int)
    featured = Post.query.filter_by(published=True, featured=True).order_by(Post.created_at.desc()).first()
    posts    = (Post.query
                .filter_by(published=True)
                .order_by(Post.created_at.desc())
                .paginate(page=page, per_page=6, error_out=False))
    categories = Category.query.all()
    popular    = (Post.query.filter_by(published=True)
                  .order_by(Post.views.desc()).limit(5).all())
    return render_template('blog/index.html',
                           posts=posts, featured=featured,
                           categories=categories, popular=popular,
                           search_form=SearchForm())


@blog_bp.route('/post/<slug>')
def post_detail(slug):
    post = Post.query.filter_by(slug=slug, published=True).first_or_404()
    post.increment_views()

    comment_form = CommentForm()
    related = (Post.query
               .filter(Post.category_id == post.category_id,
                       Post.id != post.id,
                       Post.published == True)
               .order_by(Post.created_at.desc())
               .limit(3).all())
    comments   = post.comments.filter_by(approved=True).order_by(Comment.created_at.asc()).all()
    categories = Category.query.all()
    return render_template('blog/post_detail.html',
                           post=post, comment_form=comment_form,
                           related=related, comments=comments,
                           categories=categories, search_form=SearchForm())


@blog_bp.route('/post/<slug>/comment', methods=['POST'])
def add_comment(slug):
    post = Post.query.filter_by(slug=slug, published=True).first_or_404()
    form = CommentForm()
    if form.validate_on_submit():
        comment = Comment(
            author=form.author.data,
            email=form.email.data,
            body=form.body.data,
            post_id=post.id,
        )
        db.session.add(comment)
        db.session.commit()
        flash('Your comment has been posted!', 'success')
    else:
        flash('Please fix the errors in your comment.', 'danger')
    return redirect(url_for('blog.post_detail', slug=slug) + '#comments')


@blog_bp.route('/category/<slug>')
def category(slug):
    cat  = Category.query.filter_by(slug=slug).first_or_404()
    page = request.args.get('page', 1, type=int)
    posts = (Post.query
             .filter_by(category_id=cat.id, published=True)
             .order_by(Post.created_at.desc())
             .paginate(page=page, per_page=6, error_out=False))
    categories = Category.query.all()
    return render_template('blog/category.html',
                           category=cat, posts=posts,
                           categories=categories, search_form=SearchForm())


@blog_bp.route('/tag/<slug>')
def tag(slug):
    tag_obj = Tag.query.filter_by(slug=slug).first_or_404()
    page    = request.args.get('page', 1, type=int)
    posts   = (Post.query
               .filter(Post.tags.contains(tag_obj), Post.published == True)
               .order_by(Post.created_at.desc())
               .paginate(page=page, per_page=6, error_out=False))
    categories = Category.query.all()
    return render_template('blog/tag.html',
                           tag=tag_obj, posts=posts,
                           categories=categories, search_form=SearchForm())


@blog_bp.route('/search')
def search():
    form  = SearchForm(request.args)
    query = form.q.data or ''
    page  = request.args.get('page', 1, type=int)
    posts = None
    if query:
        like = f'%{query}%'
        posts = (Post.query
                 .filter(Post.published == True,
                         or_(Post.title.ilike(like),
                             Post.content.ilike(like),
                             Post.summary.ilike(like)))
                 .order_by(Post.created_at.desc())
                 .paginate(page=page, per_page=6, error_out=False))
    categories = Category.query.all()
    return render_template('blog/search.html',
                           posts=posts, query=query,
                           categories=categories, search_form=form)

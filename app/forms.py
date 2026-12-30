from flask_wtf import FlaskForm
from wtforms import (StringField, TextAreaField, SelectField,
                     BooleanField, SubmitField, EmailField)
from wtforms.validators import DataRequired, Length, Optional, Email


class PostForm(FlaskForm):
    title       = StringField('Title', validators=[DataRequired(), Length(max=200)])
    summary     = TextAreaField('Summary', validators=[Optional(), Length(max=400)])
    content     = TextAreaField('Content (Markdown)', validators=[DataRequired()])
    cover_image = StringField('Cover Image URL', validators=[Optional(), Length(max=300)])
    category_id = SelectField('Category', coerce=int, validators=[Optional()])
    tags        = StringField('Tags (comma-separated)', validators=[Optional()])
    published   = BooleanField('Publish immediately')
    featured    = BooleanField('Feature this post')
    submit      = SubmitField('Save Post')


class CommentForm(FlaskForm):
    author  = StringField('Name',    validators=[DataRequired(), Length(max=100)])
    email   = EmailField('Email',   validators=[DataRequired(), Email()])
    body    = TextAreaField('Comment', validators=[DataRequired(), Length(min=3, max=2000)])
    submit  = SubmitField('Post Comment')


class CategoryForm(FlaskForm):
    name   = StringField('Name',  validators=[DataRequired(), Length(max=80)])
    color  = StringField('Color', validators=[Optional()])
    submit = SubmitField('Save')


class SearchForm(FlaskForm):
    class Meta:
        csrf = False          # GET-based search doesn't need CSRF
    q = StringField('Search', validators=[Optional()])

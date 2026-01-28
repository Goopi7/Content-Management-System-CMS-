from flask import Blueprint, render_template, request, redirect, url_for
from models.content import Content
from models import db

ui = Blueprint('ui', __name__)

@ui.route('/')
def index():
    contents = Content.query.all()
    return render_template('index.html', contents=contents)


@ui.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        content = Content(
            title=request.form['title'],
            body=request.form['body'],
            author=request.form['author']
        )
        db.session.add(content)
        db.session.commit()
        return redirect(url_for('ui.index'))
    return render_template('add.html')


@ui.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    content = Content.query.get_or_404(id)
    if request.method == 'POST':
        content.title = request.form['title']
        content.body = request.form['body']
        content.author = request.form['author']
        db.session.commit()
        return redirect(url_for('ui.index'))
    return render_template('edit.html', content=content)


@ui.route('/delete/<int:id>')
def delete(id):
    content = Content.query.get_or_404(id)
    db.session.delete(content)
    db.session.commit()
    return redirect(url_for('ui.index'))

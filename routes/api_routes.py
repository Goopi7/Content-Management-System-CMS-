from flask import Blueprint, request, jsonify
from models.content import Content
from models import db

api = Blueprint('api', __name__)

@api.route('/api/content', methods=['POST'])
def create_content():
    # If data is a list (bulk insert)
    data= request.json
    if isinstance(data, list):
        for item in data:
            content = Content(
                title=item['title'],
                body=item['body'],
                author=item['author']
            )
            db.session.add(content)
        db.session.commit()
        return jsonify({"message": "Bulk content created"}), 201

    # If data is a single object
    content = Content(
        title=data['title'],
        body=data['body'],
        author=data['author']
    )
    db.session.add(content)
    db.session.commit()
    return jsonify({"message": "Content created"}), 201


@api.route('/api/content', methods=['GET'])
def get_all_content():
    contents = Content.query.all()
    return jsonify([
        {
            "id": c.id,
            "title": c.title,
            "body": c.body,
            "author": c.author
        } for c in contents
    ])


@api.route('/api/content/<int:id>', methods=['PUT'])
def update_content(id):
    content = Content.query.get_or_404(id)
    data = request.json
    content.title = data['title']
    content.body = data['body']
    content.author = data['author']
    db.session.commit()
    return jsonify({"message": "Content updated"})


@api.route('/api/content/<int:id>', methods=['DELETE'])
def delete_content(id):
    content = Content.query.get_or_404(id)
    db.session.delete(content)
    db.session.commit()
    return jsonify({"message": "Content deleted"})

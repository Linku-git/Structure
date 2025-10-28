from flask import Blueprint, render_template, jsonify
from flask_login import login_required
from models import Category, Document
from sqlalchemy import asc

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
@login_required
def index():
    # Get all categories with their documents
    categories = Category.query.filter_by(parent_id=None).order_by(asc(Category.order)).all()

    # Build hierarchical structure
    tree_data = []
    for category in categories:
        cat_data = {
            'id': category.id,
            'name': category.name,
            'description': category.description,
            'documents': []
        }

        # Get documents for this category
        documents = Document.query.filter_by(category_id=category.id).order_by(asc(Document.order)).all()

        for doc in documents:
            doc_data = {
                'id': doc.id,
                'title': doc.title,
                'description': doc.description,
                'content': doc.content,
                'level': doc.level,
                'has_image': doc.has_image,
                'image_path': doc.image_path,
                'file_path': doc.file_path,
                'status': doc.status,
                'uploaded_by': doc.uploader.username if doc.uploader else None,
                'uploaded_at': doc.uploaded_at.strftime('%Y-%m-%d %H:%M') if doc.uploaded_at else None,
                'verified_by': doc.verifier.username if doc.verifier else None,
                'verified_at': doc.verified_at.strftime('%Y-%m-%d %H:%M') if doc.verified_at else None,
                'file_size': doc.file_size
            }
            cat_data['documents'].append(doc_data)

        tree_data.append(cat_data)

    return render_template('index.html', categories=tree_data)


@main_bp.route('/about')
@login_required
def about():
    return render_template('about.html')

from flask import Blueprint, jsonify, request, current_app, send_from_directory
from flask_login import login_required, current_user
from models import Category, Document, AuditLog
from app import db
from werkzeug.utils import secure_filename
from datetime import datetime
import os

api_bp = Blueprint('api', __name__)

def allowed_file(filename):
    ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx', 'txt', 'png', 'jpg', 'jpeg', 'xls', 'xlsx', 'zip', 'rar'}
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@api_bp.route('/documents', methods=['GET'])
@login_required
def get_documents():
    category_id = request.args.get('category_id')

    if category_id:
        documents = Document.query.filter_by(category_id=category_id).order_by(Document.order).all()
    else:
        documents = Document.query.order_by(Document.order).all()

    result = []
    for doc in documents:
        result.append({
            'id': doc.id,
            'title': doc.title,
            'description': doc.description,
            'content': doc.content,
            'level': doc.level,
            'file_path': doc.file_path,
            'category_id': doc.category_id
        })

    return jsonify(result)


@api_bp.route('/documents/<int:doc_id>', methods=['GET'])
@login_required
def get_document(doc_id):
    document = Document.query.get_or_404(doc_id)

    return jsonify({
        'id': document.id,
        'title': document.title,
        'description': document.description,
        'content': document.content,
        'level': document.level,
        'file_path': document.file_path,
        'has_image': document.has_image,
        'image_path': document.image_path,
        'category': {
            'id': document.category.id,
            'name': document.category.name
        }
    })


@api_bp.route('/documents', methods=['POST'])
@login_required
def create_document():
    if current_user.role != 'admin':
        return jsonify({'error': 'Unauthorized'}), 403

    data = request.form
    file = request.files.get('file')

    document = Document(
        title=data.get('title'),
        description=data.get('description'),
        content=data.get('content'),
        level=int(data.get('level', 1)),
        order=int(data.get('order', 0)),
        category_id=int(data.get('category_id')),
        created_by=current_user.id
    )

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        document.file_path = filename
        document.file_type = filename.rsplit('.', 1)[1].lower()

    db.session.add(document)
    db.session.commit()

    # Log the action
    log = AuditLog(
        user_id=current_user.id,
        action='create_document',
        entity_type='document',
        entity_id=document.id,
        details=f'Created document: {document.title}',
        ip_address=request.remote_addr
    )
    db.session.add(log)
    db.session.commit()

    return jsonify({'message': 'Document created', 'id': document.id}), 201


@api_bp.route('/documents/<int:doc_id>', methods=['PUT'])
@login_required
def update_document(doc_id):
    if current_user.role != 'admin':
        return jsonify({'error': 'Unauthorized'}), 403

    document = Document.query.get_or_404(doc_id)
    data = request.get_json()

    if 'title' in data:
        document.title = data['title']
    if 'description' in data:
        document.description = data['description']
    if 'content' in data:
        document.content = data['content']
    if 'level' in data:
        document.level = data['level']
    if 'order' in data:
        document.order = data['order']

    db.session.commit()

    # Log the action
    log = AuditLog(
        user_id=current_user.id,
        action='update_document',
        entity_type='document',
        entity_id=document.id,
        details=f'Updated document: {document.title}',
        ip_address=request.remote_addr
    )
    db.session.add(log)
    db.session.commit()

    return jsonify({'message': 'Document updated'})


@api_bp.route('/documents/<int:doc_id>', methods=['DELETE'])
@login_required
def delete_document(doc_id):
    if current_user.role != 'admin':
        return jsonify({'error': 'Unauthorized'}), 403

    document = Document.query.get_or_404(doc_id)
    title = document.title

    db.session.delete(document)
    db.session.commit()

    # Log the action
    log = AuditLog(
        user_id=current_user.id,
        action='delete_document',
        entity_type='document',
        entity_id=doc_id,
        details=f'Deleted document: {title}',
        ip_address=request.remote_addr
    )
    db.session.add(log)
    db.session.commit()

    return jsonify({'message': 'Document deleted'})


@api_bp.route('/categories', methods=['GET'])
@login_required
def get_categories():
    categories = Category.query.order_by(Category.order).all()

    result = []
    for cat in categories:
        result.append({
            'id': cat.id,
            'name': cat.name,
            'description': cat.description,
            'order': cat.order,
            'parent_id': cat.parent_id
        })

    return jsonify(result)


@api_bp.route('/documents/<int:doc_id>/upload', methods=['POST'])
@login_required
def upload_document_file(doc_id):
    """Upload a file for a specific document"""
    document = Document.query.get_or_404(doc_id)

    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400

    if not allowed_file(file.filename):
        return jsonify({'error': 'File type not allowed'}), 400

    # Generate unique filename to avoid conflicts
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    original_filename = secure_filename(file.filename)
    filename = f"{doc_id}_{timestamp}_{original_filename}"

    # Ensure upload folder exists
    os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)

    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    # Get file size
    file_size = os.path.getsize(filepath)

    # Update document
    document.file_path = filename
    document.file_type = original_filename.rsplit('.', 1)[1].lower()
    document.file_size = file_size
    document.uploaded_by = current_user.id
    document.uploaded_at = datetime.utcnow()
    document.status = 'ongoing'  # Set status to ongoing after upload

    db.session.commit()

    # Log the action
    log = AuditLog(
        user_id=current_user.id,
        action='upload_file',
        entity_type='document',
        entity_id=document.id,
        details=f'Uploaded file for document: {document.title}',
        ip_address=request.remote_addr
    )
    db.session.add(log)
    db.session.commit()

    return jsonify({
        'message': 'File uploaded successfully',
        'file_path': filename,
        'file_size': file_size,
        'uploaded_by': current_user.username,
        'status': document.status
    }), 200


@api_bp.route('/documents/<int:doc_id>/status', methods=['PUT'])
@login_required
def update_document_status(doc_id):
    """Update document status and verification"""
    document = Document.query.get_or_404(doc_id)
    data = request.get_json()

    new_status = data.get('status')
    if new_status not in ['not_ready', 'ongoing', 'ready']:
        return jsonify({'error': 'Invalid status'}), 400

    old_status = document.status
    document.status = new_status

    # If status is set to ready, mark as verified by current user
    if new_status == 'ready' and current_user.role == 'admin':
        document.verified_by = current_user.id
        document.verified_at = datetime.utcnow()

    db.session.commit()

    # Log the action
    log = AuditLog(
        user_id=current_user.id,
        action='update_status',
        entity_type='document',
        entity_id=document.id,
        details=f'Changed status from {old_status} to {new_status} for: {document.title}',
        ip_address=request.remote_addr
    )
    db.session.add(log)
    db.session.commit()

    return jsonify({
        'message': 'Status updated successfully',
        'status': document.status,
        'verified_by': current_user.username if document.verified_by else None
    }), 200


@api_bp.route('/uploads/<filename>')
@login_required
def download_file(filename):
    """Download uploaded file"""
    return send_from_directory(current_app.config['UPLOAD_FOLDER'], filename, as_attachment=True)

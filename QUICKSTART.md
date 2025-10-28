# Quick Start Guide - Upload & Verification Features

## For New Users

### 1. Start the Application

**Using Docker (Recommended):**
```bash
# Start all services
docker-compose up -d

# Initialize database
docker-compose exec web python init_db.py

# Access application
# Open browser: http://localhost:5000
```

**Without Docker:**
```bash
# Install dependencies
pip install -r requirements.txt

# Initialize database
python init_db.py

# Run application
python app.py

# Open browser: http://localhost:5000
```

### 2. Login

**Default Credentials:**
- Username: `admin`
- Password: `admin123`

⚠️ **Important**: Change this password immediately after first login!

### 3. Using the Upload Feature

1. **Find a document** in the tree structure
2. **Click the 📤 button** next to the document title
3. **Select your file** from the file picker
4. **Wait for upload** - You'll see a loading indicator
5. **Success!** - The status will change to "⏳ Ongoing"

### 4. Downloading Files

1. **Look for the 📥 button** - Only visible if file exists
2. **Click to download** - File downloads directly
3. **Disabled button** = No file uploaded yet

### 5. Understanding Status

| Badge | Meaning | Color |
|-------|---------|-------|
| ✗ Not Ready | No file or needs work | Red |
| ⏳ Ongoing | Uploaded, pending review | Yellow |
| ✓ Ready | Verified and approved | Green |

## For Administrators

### 1. Verifying Documents

1. **Review uploaded file** - Click 📥 to download
2. **Use status dropdown** - Select appropriate status:
   - Choose "Not Ready" if revision needed
   - Choose "Ongoing" if still in progress
   - Choose "Ready" if approved
3. **Auto-verification** - You're marked as verifier when setting to "Ready"

### 2. Managing Users

```python
# Access Flask shell
docker-compose exec web python

# In Python shell:
from app import create_app, db
from models import User

app = create_app()
with app.app_context():
    # Create new admin user
    admin = User(
        username='newadmin',
        email='admin@example.com',
        role='admin'
    )
    admin.set_password('SecurePassword123')
    db.session.add(admin)
    db.session.commit()

    # Create regular user
    user = User(
        username='john',
        email='john@example.com',
        role='user'
    )
    user.set_password('UserPassword123')
    db.session.add(user)
    db.session.commit()
```

### 3. Viewing Audit Logs

```python
# In Flask shell
from models import AuditLog

with app.app_context():
    # Get recent uploads
    uploads = AuditLog.query.filter_by(action='upload_file').order_by(AuditLog.created_at.desc()).limit(10).all()

    for log in uploads:
        print(f"{log.user.username} - {log.action} - {log.details} - {log.created_at}")

    # Get status changes
    status_changes = AuditLog.query.filter_by(action='update_status').order_by(AuditLog.created_at.desc()).limit(10).all()

    for log in status_changes:
        print(f"{log.user.username} - {log.details} - {log.created_at}")
```

## For Existing Installations

### Migrate Your Database

```bash
# Backup first!
docker-compose exec db pg_dump -U postgres marrakech_mobilite > backup.sql

# Run migration
docker-compose exec web python migrate_add_upload_fields.py

# Restart
docker-compose restart web
```

## Common Tasks

### Check Upload Folder Size

```bash
# Linux/Mac
du -sh uploads/

# Windows
dir uploads /s
```

### Clean Old Uploads (Careful!)

```python
# In Flask shell
import os
from app import create_app
from models import Document

app = create_app()
with app.app_context():
    # List all files in uploads folder
    upload_folder = app.config['UPLOAD_FOLDER']
    files_in_folder = set(os.listdir(upload_folder))

    # Get all file paths from database
    files_in_db = set([doc.file_path for doc in Document.query.all() if doc.file_path])

    # Find orphaned files
    orphaned = files_in_folder - files_in_db

    print(f"Files in folder: {len(files_in_folder)}")
    print(f"Files in database: {len(files_in_db)}")
    print(f"Orphaned files: {len(orphaned)}")

    # Optionally delete orphaned files
    # for file in orphaned:
    #     os.remove(os.path.join(upload_folder, file))
```

### Export Document Status Report

```python
# In Flask shell
from models import Document, Category
import csv

with app.app_context():
    with open('status_report.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Category', 'Document', 'Status', 'Uploaded By', 'Uploaded At', 'Verified By', 'Verified At'])

        for doc in Document.query.all():
            writer.writerow([
                doc.category.name,
                doc.title,
                doc.status,
                doc.uploader.username if doc.uploader else '',
                doc.uploaded_at or '',
                doc.verifier.username if doc.verifier else '',
                doc.verified_at or ''
            ])

    print("Report exported to status_report.csv")
```

## Troubleshooting

### Upload Button Not Working
1. Check if you're logged in
2. Check browser console for errors
3. Verify file size < 16MB
4. Check file type is allowed

### Can't Change Status
1. Verify you're logged in as admin
2. Check user role: `SELECT username, role FROM users;`
3. Review browser console for errors

### Files Not Downloading
1. Check if file exists: `ls uploads/`
2. Verify file path in database
3. Check file permissions
4. Review application logs

### Database Connection Issues
```bash
# Check PostgreSQL is running
docker-compose ps

# View database logs
docker-compose logs db

# Connect to database
docker-compose exec db psql -U postgres marrakech_mobilite
```

## Getting Help

1. **Check logs**:
   ```bash
   docker-compose logs web
   ```

2. **View database**:
   - Open Adminer: http://localhost:8080
   - Server: db
   - Username: postgres
   - Password: postgres
   - Database: marrakech_mobilite

3. **Check documentation**:
   - README.md - Complete documentation
   - FEATURES.md - Feature details
   - CHANGELOG.md - Recent changes

## Next Steps

1. ✅ Change admin password
2. ✅ Create user accounts
3. ✅ Test upload/download
4. ✅ Configure production settings
5. ✅ Set up backups
6. ✅ Review audit logs regularly

Happy uploading! 🚀

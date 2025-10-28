# Changelog

## Version 2.0.0 - Document Upload & Verification System

### Added Features

#### 1. File Upload System
- Upload button (📤) next to each document node
- Support for multiple file types (PDF, DOC, DOCX, TXT, XLS, XLSX, PNG, JPG, ZIP, RAR)
- Automatic file naming with timestamp to prevent conflicts
- File size tracking
- Upload progress indication
- Success/error notifications

#### 2. File Download System
- Download button (📥) next to each document node
- Disabled state when no file is uploaded
- Direct file download via API endpoint
- Secure file serving through Flask

#### 3. Document Status System
- Three status levels:
  - **Not Ready** (red badge) - Initial state or needs revision
  - **Ongoing** (yellow badge) - File uploaded, pending review
  - **Ready** (green badge) - Verified and approved
- Visual status badges with icons
- Auto-status update to "Ongoing" upon file upload
- Admin-only status dropdown for manual status changes

#### 4. User Tracking
- **Uploaded By**: Track which user uploaded the file
- **Uploaded At**: Timestamp of upload
- **Verified By**: Track which admin verified the document
- **Verified At**: Timestamp of verification
- Visual display of user information below each document

#### 5. Verification Workflow
- Admin review process
- Automatic verification tracking
- Admin marked as verifier when setting status to "Ready"
- Audit logging of all status changes

#### 6. Enhanced UI/UX
- New node layout with action buttons
- Status badges with color coding
- User info display row
- Responsive design for mobile devices
- Hover effects and tooltips
- Smooth animations

### Modified Files

#### Backend:
- **models.py** - Added new fields to Document model:
  - `status` (VARCHAR)
  - `file_size` (INTEGER)
  - `uploaded_by` (Foreign Key to User)
  - `uploaded_at` (TIMESTAMP)
  - `verified_by` (Foreign Key to User)
  - `verified_at` (TIMESTAMP)

- **routes/api.py** - New endpoints:
  - `POST /api/documents/<id>/upload` - Upload file
  - `PUT /api/documents/<id>/status` - Update status
  - `GET /api/uploads/<filename>` - Download file

- **routes/main.py** - Updated to include new fields in document data

#### Frontend:
- **templates/index.html** - Complete redesign:
  - Node wrapper structure
  - Upload/Download buttons
  - Status badges
  - User tracking display
  - Status dropdown (admin only)
  - JavaScript handlers for upload and status updates

- **static/css/style.css** - New styles:
  - Button styles for upload/download
  - Status badge colors
  - Node wrapper layout
  - Info row styling
  - Responsive mobile styles

#### Configuration:
- **migrate_add_upload_fields.py** - Migration script for existing databases
- **FEATURES.md** - Complete feature documentation
- **README.md** - Updated with new features and workflows

### Database Changes

New columns in `documents` table:
```sql
status VARCHAR(20) DEFAULT 'not_ready'
file_size INTEGER
uploaded_by INTEGER REFERENCES users(id)
uploaded_at TIMESTAMP
verified_by INTEGER REFERENCES users(id)
verified_at TIMESTAMP
```

### API Changes

#### New Endpoints:
- `POST /api/documents/<int:doc_id>/upload`
- `PUT /api/documents/<int:doc_id>/status`
- `GET /api/uploads/<filename>`

#### Updated Responses:
Document responses now include:
- `status`
- `uploaded_by`
- `uploaded_at`
- `verified_by`
- `verified_at`
- `file_size`

### Security Enhancements
- File type validation
- Secure filename handling
- File size limits (16MB default)
- Admin-only status changes
- Audit logging for all uploads and status changes
- IP address tracking

### User Experience Improvements
- Real-time upload progress
- Success/error notifications
- Disabled states for unavailable actions
- Tooltips for all buttons
- Visual feedback on hover
- Automatic page reload after successful operations

### Migration Guide

For existing installations:

1. **Backup your database**
2. **Run migration script**:
   ```bash
   python migrate_add_upload_fields.py
   ```
3. **Restart application**:
   ```bash
   docker-compose restart web
   ```

For new installations:
- Simply run `python init_db.py` - all fields will be created automatically

### Breaking Changes
None - All changes are backwards compatible

### Known Issues
- None reported

### Future Improvements
See FEATURES.md for planned enhancements

---

## Version 1.0.0 - Initial Release

### Features
- User authentication system
- Role-based access control
- Hierarchical document structure
- PostgreSQL database
- Docker support
- RESTful API
- Audit logging
- Responsive design

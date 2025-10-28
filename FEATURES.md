# New Features Guide

## Document Upload & Verification System

### Overview
Each document node in the tree structure now has:
- 📤 **Upload Button** - Upload files to the document
- 📥 **Download Button** - Download uploaded files
- **Status Badge** - Visual indicator of document status
- **User Tracking** - See who uploaded and verified
- **Status Dropdown** (Admin only) - Change document status

### Status System

#### Status Types:
- **✗ Not Ready** (Red) - No file uploaded or needs revision
- **⏳ Ongoing** (Yellow) - File uploaded, pending review
- **✓ Ready** (Green) - Verified and approved

### User Capabilities

#### Regular Users Can:
- Upload files to any document node
- Download files from documents
- View who uploaded and verified files
- See document status

#### Administrators Can:
- All regular user capabilities, plus:
- Change document status via dropdown
- Verify documents (auto-marked when setting to "Ready")
- View audit logs of all changes

### Supported File Types
- Documents: `.pdf`, `.doc`, `.docx`, `.txt`
- Spreadsheets: `.xls`, `.xlsx`
- Images: `.png`, `.jpg`, `.jpeg`
- Archives: `.zip`, `.rar`

### Upload Workflow

1. **User uploads a file**
   - Click 📤 button
   - Select file from computer
   - File uploads with progress indicator
   - Status automatically changes to "Ongoing"
   - User is recorded as uploader with timestamp

2. **Admin reviews the file**
   - Download and review the file
   - Use status dropdown to change status
   - Options: "Not Ready", "Ongoing", or "Ready"

3. **Admin verifies (optional)**
   - Set status to "Ready"
   - Admin is automatically recorded as verifier
   - Timestamp is recorded

4. **All changes are logged**
   - Every action is tracked in audit logs
   - Who, what, when, and from where (IP)

### Visual Indicators

Each document node displays:
```
[Document Title] [Status Badge] [📤] [📥] [Status Dropdown]

👤 username (2025-01-15 14:30)  ← Uploaded by
✓ admin (2025-01-15 15:00)      ← Verified by
```

### API Endpoints

#### Upload a file:
```bash
POST /api/documents/{id}/upload
Content-Type: multipart/form-data
Body: file=@document.pdf
```

#### Update status:
```bash
PUT /api/documents/{id}/status
Content-Type: application/json
Body: {"status": "ready"}
```

#### Download file:
```bash
GET /api/uploads/{filename}
```

### Database Fields

New fields added to Document model:
- `status` - Current document status
- `uploaded_by` - User ID who uploaded
- `uploaded_at` - Timestamp of upload
- `verified_by` - User ID who verified
- `verified_at` - Timestamp of verification
- `file_size` - Size of uploaded file in bytes

### Best Practices

1. **Upload meaningful filenames** - Use descriptive names
2. **Verify promptly** - Admins should review uploads quickly
3. **Use status correctly**:
   - Set to "Not Ready" if revision needed
   - Set to "Ongoing" during work in progress
   - Set to "Ready" only when fully approved
4. **Check audit logs** - Review logs regularly for compliance

### Troubleshooting

#### Upload fails
- Check file size (max 16MB)
- Verify file type is allowed
- Check network connection
- Ensure you're logged in

#### Download doesn't work
- Verify file was uploaded successfully
- Check if file still exists on server
- Ensure you have proper permissions

#### Status won't change
- Only admins can change status via dropdown
- Regular users see status change after upload
- Check your user role in profile

### Future Enhancements

Planned features:
- [ ] Bulk upload/download
- [ ] File versioning
- [ ] Document preview
- [ ] Email notifications
- [ ] Advanced search
- [ ] Export reports
- [ ] File expiration dates
- [ ] Comment system

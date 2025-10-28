# Marrakech Mobilité - Flask Application

A Flask-based web application for managing and visualizing Marrakech Mobilité documentation with PostgreSQL database backend and Docker support.

## Features

- **User Authentication** (login, register, logout)
- **Role-based Access Control** (admin/user)
- **Hierarchical Document Structure** visualization
- **File Upload & Download** for each document node
- **Document Status Tracking** (Ready, Ongoing, Not Ready)
- **Upload Verification System** with admin approval
- **User Tracking** - See who uploaded and verified each document
- **PostgreSQL Database** for data persistence
- **RESTful API** for document management
- **Audit Logging** for all user actions
- **Dockerized Deployment**
- **Responsive Design** for mobile and desktop

## Technology Stack

- **Backend**: Flask 3.0
- **Database**: PostgreSQL 15
- **ORM**: SQLAlchemy
- **Authentication**: Flask-Login
- **Containerization**: Docker & Docker Compose
- **WSGI Server**: Gunicorn

## Project Structure

```
Structure/
├── app.py                 # Flask application factory
├── config.py             # Configuration settings
├── models.py             # Database models
├── init_db.py            # Database initialization script
├── requirements.txt      # Python dependencies
├── Dockerfile           # Docker configuration
├── docker-compose.yml   # Docker Compose configuration
├── .env.example         # Environment variables template
├── routes/
│   ├── __init__.py
│   ├── auth.py          # Authentication routes
│   ├── main.py          # Main application routes
│   └── api.py           # API endpoints
├── templates/
│   ├── base.html        # Base template
│   ├── index.html       # Main page
│   └── auth/
│       ├── login.html   # Login page
│       └── register.html # Registration page
├── static/
│   ├── css/
│   │   └── style.css    # Application styles
│   └── js/
│       └── main.js      # JavaScript functionality
└── uploads/             # User uploaded files
```

## Database Models

### User
- Authentication and user management
- Roles: admin, user
- Password hashing with Werkzeug

### Category
- Hierarchical organization of documents
- Self-referential relationship for nested categories

### Document
- Document metadata and content
- File upload support with multiple format support
- Hierarchical levels (1, 2, 3)
- **Status tracking** (not_ready, ongoing, ready)
- **Upload tracking** (uploaded_by, uploaded_at)
- **Verification tracking** (verified_by, verified_at)
- File size tracking

### AuditLog
- Track user actions (login, upload, verify, etc.)
- Security and compliance
- IP address logging

## Quick Start with Docker

### Prerequisites
- Docker
- Docker Compose

### Installation

1. Clone or download the project:
```bash
cd Structure
```

2. Copy the environment template:
```bash
cp .env.example .env
```

3. Edit `.env` and update the SECRET_KEY:
```
SECRET_KEY=your-very-secure-random-secret-key-here
```

4. Build and start the containers:
```bash
docker-compose up --build
```

5. In a new terminal, initialize the database:
```bash
docker-compose exec web python init_db.py
```

6. Access the application:
- **Web App**: http://localhost:5000
- **Adminer** (Database GUI): http://localhost:8080

7. Login with default credentials:
- **Username**: admin
- **Password**: admin123

**IMPORTANT**: Change the admin password immediately after first login!

## Manual Setup (Without Docker)

### Prerequisites
- Python 3.11+
- PostgreSQL 15+

### Installation

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up PostgreSQL:
```bash
# Create database
createdb marrakech_mobilite
```

4. Configure environment:
```bash
cp .env.example .env
# Edit .env with your database credentials and secret key
```

5. Initialize the database:
```bash
python init_db.py
```

6. Run the application:
```bash
python app.py
```

7. Access at http://localhost:5000

## API Endpoints

### Authentication
- `POST /auth/login` - User login
- `POST /auth/register` - User registration
- `GET /auth/logout` - User logout

### Documents (Requires Authentication)
- `GET /api/documents` - List all documents
- `GET /api/documents/<id>` - Get document details
- `POST /api/documents` - Create document (admin only)
- `PUT /api/documents/<id>` - Update document (admin only)
- `DELETE /api/documents/<id>` - Delete document (admin only)
- **`POST /api/documents/<id>/upload`** - Upload file for document
- **`PUT /api/documents/<id>/status`** - Update document status
- **`GET /api/uploads/<filename>`** - Download uploaded file

### Categories (Requires Authentication)
- `GET /api/categories` - List all categories

## Development

### Database Migrations

To create a new migration after model changes:

```bash
# Initialize migrations (first time only)
flask db init

# Create migration
flask db migrate -m "Description of changes"

# Apply migration
flask db upgrade
```

### Adding New Documents

Documents can be added via:
1. **API**: Use the POST `/api/documents` endpoint (admin only)
2. **Database**: Directly insert into the database
3. **Init Script**: Modify `init_db.py` for initial data

### User Roles

- **admin**: Full access to all features, can create/edit/delete documents, verify uploads, change document status
- **user**: Can view documents, upload files, but cannot verify or change status

## Using the Upload & Verification Features

### For All Users:
1. **Upload Files**: Click the 📤 (upload) button next to any document node
2. **Download Files**: Click the 📥 (download) button to download uploaded files
3. **View Status**: Each document shows a colored badge (✓ Ready, ⏳ Ongoing, ✗ Not Ready)
4. **Track Changes**: See who uploaded and verified each document with timestamps

### For Administrators:
1. **Change Status**: Use the dropdown menu to change document status
   - **Not Ready**: Initial state, no file uploaded or file needs work
   - **Ongoing**: File uploaded but pending review
   - **Ready**: File verified and approved
2. **Verify Documents**: When setting status to "Ready", you're automatically marked as the verifier

### Workflow:
1. User uploads a file → Status automatically changes to "Ongoing"
2. Admin reviews the file
3. Admin sets status to "Ready" (if approved) or "Not Ready" (if revision needed)
4. All changes are logged with username and timestamp

### Migrating Existing Database

If you already have a database and want to add the new upload features:

```bash
# Run the migration script
python migrate_add_upload_fields.py
```

## Docker Commands

```bash
# Start services
docker-compose up

# Start in background
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs -f

# Rebuild containers
docker-compose up --build

# Access Flask shell
docker-compose exec web python
```

## Security Considerations

1. **Change default admin password** immediately
2. **Update SECRET_KEY** in production
3. **Use strong database passwords**
4. **Enable HTTPS** in production
5. **Regularly backup database**
6. **Review audit logs** for suspicious activity

## Production Deployment

For production:

1. Update `.env` with production values:
```
FLASK_ENV=production
SECRET_KEY=<strong-random-key>
DATABASE_URL=postgresql://user:pass@host:5432/db
```

2. Use environment variables in docker-compose:
```yaml
environment:
  - FLASK_ENV=production
  - SECRET_KEY=${SECRET_KEY}
```

3. Configure reverse proxy (nginx/Apache)
4. Set up SSL certificates
5. Configure backups
6. Set up monitoring

## Troubleshooting

### Database Connection Issues
```bash
# Check PostgreSQL is running
docker-compose ps

# Check logs
docker-compose logs db
```

### Permission Issues
```bash
# Fix uploads directory
chmod 755 uploads/
```

### Reset Database
```bash
docker-compose down -v
docker-compose up
docker-compose exec web python init_db.py
```

## Future Enhancements

Potential features to add:
- Document versioning
- Advanced search functionality
- Export to PDF
- Email notifications
- Multi-language support
- Document approval workflow
- Analytics dashboard
- File preview functionality

## Support

For issues and questions, please check:
- Application logs: `docker-compose logs web`
- Database logs: `docker-compose logs db`
- Adminer: http://localhost:8080 for database inspection

## License

Proprietary - Marrakech Mobilité

## Contributors

- Initial conversion from HTML to Flask application

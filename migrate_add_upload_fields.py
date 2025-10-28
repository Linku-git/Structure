"""
Migration script to add upload tracking and status fields to existing database
Run this if you already have a database and want to add the new fields
"""
from app import create_app, db
from sqlalchemy import text

def migrate_database():
    app = create_app()

    with app.app_context():
        print("Starting database migration...")

        try:
            # Add new columns to documents table
            with db.engine.connect() as conn:
                # Check if columns already exist
                result = conn.execute(text("""
                    SELECT column_name
                    FROM information_schema.columns
                    WHERE table_name='documents' AND column_name='status'
                """))

                if result.fetchone() is None:
                    print("Adding new columns to documents table...")

                    # Add status column
                    conn.execute(text("""
                        ALTER TABLE documents
                        ADD COLUMN status VARCHAR(20) DEFAULT 'not_ready'
                    """))
                    conn.commit()

                    # Add file_size column
                    conn.execute(text("""
                        ALTER TABLE documents
                        ADD COLUMN file_size INTEGER
                    """))
                    conn.commit()

                    # Add uploaded_by column
                    conn.execute(text("""
                        ALTER TABLE documents
                        ADD COLUMN uploaded_by INTEGER REFERENCES users(id)
                    """))
                    conn.commit()

                    # Add uploaded_at column
                    conn.execute(text("""
                        ALTER TABLE documents
                        ADD COLUMN uploaded_at TIMESTAMP
                    """))
                    conn.commit()

                    # Add verified_by column
                    conn.execute(text("""
                        ALTER TABLE documents
                        ADD COLUMN verified_by INTEGER REFERENCES users(id)
                    """))
                    conn.commit()

                    # Add verified_at column
                    conn.execute(text("""
                        ALTER TABLE documents
                        ADD COLUMN verified_at TIMESTAMP
                    """))
                    conn.commit()

                    print("✓ Migration completed successfully!")
                    print("  - Added 'status' column (default: 'not_ready')")
                    print("  - Added 'file_size' column")
                    print("  - Added 'uploaded_by' column")
                    print("  - Added 'uploaded_at' column")
                    print("  - Added 'verified_by' column")
                    print("  - Added 'verified_at' column")
                else:
                    print("Columns already exist. Migration not needed.")

        except Exception as e:
            print(f"Error during migration: {e}")
            print("\nIf you're starting fresh, you can drop the database and run init_db.py instead.")

if __name__ == '__main__':
    migrate_database()

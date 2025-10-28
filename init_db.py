"""
Database initialization script
Creates tables and populates with initial data from the original HTML
"""
from app import create_app, db
from models import User, Category, Document

def init_database():
    app = create_app()

    with app.app_context():
        # Create all tables
        print("Creating database tables...")
        db.create_all()

        # Create admin user
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            print("Creating admin user...")
            admin = User(
                username='admin',
                email='admin@marrakechmobilite.ma',
                first_name='Admin',
                last_name='System',
                role='admin'
            )
            admin.set_password('admin123')  # Change this password!
            db.session.add(admin)
            db.session.commit()
            print("Admin user created: username='admin', password='admin123'")

        # Check if categories already exist
        if Category.query.count() > 0:
            print("Database already initialized with data.")
            return

        print("Populating database with initial data...")

        # Create categories (sections from the HTML)
        dce = Category(name="DCE (Dossier de Consultation des Entreprises)",
                      description="", order=0)
        admin_cat = Category(name="1. Dossier Administratif",
                           description="", order=1)
        tech_cat = Category(name="2. Mémoire Technique",
                          description="", order=2)
        fin_cat = Category(name="3. Mémoire financier",
                         description="", order=3)

        db.session.add_all([dce, admin_cat, tech_cat, fin_cat])
        db.session.commit()

        # DCE Documents
        doc_dce = Document(
            title="Télécharger le DCE",
            description="",
            content="",
            level=1,
            order=0,
            category_id=dce.id,
            created_by=admin.id
        )
        db.session.add(doc_dce)

        # Administrative Documents
        admin_docs = [
            ("Lettre de candidature et de motivation", 1, 0,
             "Présentée par Supratours SA – Groupe ONCF.<br>Référence à la création de la filiale SUM – Supratours Urbain Mobility.<br>Engagement à accompagner la mise en œuvre du nouveau modèle de gestion déléguée de Marrakech Mobilité."),
            ("Engagement de création de la filiale SUM", 1, 1,
             "Projet de statuts, capital, siège, gouvernance, ancrage à Marrakech."),
            ("Pouvoirs et habilitations", 1, 2,
             "Procurations, délégations de signature, désignation du mandataire."),
            ("Attestations administratives et fiscales", 1, 3,
             "CNSS, DGI, AMO, conformité juridique.<br>Attestations bancaires, casier judiciaire, probité."),
            ("Engagement sur le respect du cadre juridique et contractuel DSP", 1, 4,
             "Acceptation sans réserve du cahier des charges.<br>Règlement de consultation et futur contrat de gestion déléguée."),
        ]

        for title, level, order, content in admin_docs:
            doc = Document(
                title=title,
                description="",
                content=content,
                level=level,
                order=order,
                category_id=admin_cat.id,
                created_by=admin.id
            )
            db.session.add(doc)

        # Technical Documents (subset - add more as needed)
        tech_docs = [
            ("Présentation de Supratours et de SUM", 1, 0,
             "Historique, expertise, et ancrage de Supratours dans le groupe ONCF.<br>Création de SUM – Supratours Urbain Mobility comme opérateur dédié à la mobilité urbaine.<br>Vision stratégique : du transport interurbain à la mobilité intégrée urbaine et durable.<br>Références techniques, financières et institutionnelles au Maroc et à l'international."),
            ("Compréhension du périmètre et du contexte de rupture", 1, 1,
             "Analyse du périmètre de Marrakech Mobilité SA : population, zones, pôles d'attraction.<br>Objectifs du nouveau modèle : performance, inclusion, transition énergétique, souveraineté numérique.<br>Contexte de rupture : fin du modèle historique, nouvelle gouvernance publique locale.<br>Nouveaux enjeux : transport à la demande, uberisation du marché marocain, mobilité douce, horizon CAN 2025 / Coupe du Monde 2030."),
            ("Organisation de l'exploitation", 1, 2,
             "Chaque étape est régie par une préparation, une offre technique, une offre économique, et une transition vers l'étape suivante."),
            ("Étape 1 – Pré-exploitation", 2, 3,
             "Préparation du dispositif opérationnel dès la phase d'appel d'offres.<br>Audit du réseau existant, inventaire des biens, plan de transfert du personnel.<br>Mise en place de la filiale SUM et du dispositif de préfiguration."),
            ("Étape 2 – Exploitation du réseau actuel", 2, 4,
             "Reprise de service sans interruption.<br>Stabilisation sociale et technique.<br>Diagnostic en conditions réelles (trafic, lignes, recettes)."),
        ]

        for title, level, order, content in tech_docs:
            doc = Document(
                title=title,
                description="",
                content=content,
                level=level,
                order=order,
                category_id=tech_cat.id,
                created_by=admin.id
            )
            db.session.add(doc)

        # Financial Documents
        fin_docs = [
            ("Politique tarifaire évolutive et différenciée", 1, 0, ""),
            ("Plan d'investissement (CAPEX)", 2, 1,
             "Détail par phase et par famille d'équipements."),
            ("Compte d'exploitation prévisionnel (10 ans)", 2, 2,
             "Scénarios d'exploitation progressive et d'évolution tarifaire."),
            ("Structure de financement", 2, 3,
             "Répartition des apports, emprunts, partenariats, fonds verts."),
        ]

        for title, level, order, content in fin_docs:
            doc = Document(
                title=title,
                description="",
                content=content,
                level=level,
                order=order,
                category_id=fin_cat.id,
                created_by=admin.id
            )
            db.session.add(doc)

        db.session.commit()
        print("Database initialized successfully!")
        print("\nYou can now login with:")
        print("  Username: admin")
        print("  Password: admin123")
        print("\nPlease change the admin password after first login!")

if __name__ == '__main__':
    init_database()

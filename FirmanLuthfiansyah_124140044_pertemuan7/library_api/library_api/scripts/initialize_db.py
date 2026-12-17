import transaction
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config

from ..models import get_database_url, get_session_factory, get_tm_session
from ..models.category import Category
from ..models.book import Book


def main():
    config_uri = 'development.ini'
    setup_logging(config_uri)
    settings = get_appsettings(config_uri)
    settings['sqlalchemy.url'] = get_database_url()

    engine = engine_from_config(settings, 'sqlalchemy.')
    session_factory = get_session_factory(engine)

    with transaction.manager:
        dbsession = get_tm_session(session_factory, transaction.manager)

        categories = {}
        for name, desc in [
            ('Teknologi', 'Buku seputar pemrograman dan teknologi'),
            ('Novel', 'Buku fiksi dan cerita'),
        ]:
            cat = dbsession.query(Category).filter_by(name=name).first()
            if not cat:
                cat = Category(name=name, description=desc)
                dbsession.add(cat)
                dbsession.flush()
            categories[name] = cat

        seed_books = [
            dict(title='Belajar Python', author='Budi Santoso', isbn='ISBN-1001',
                 year=2022, price=95000, stock=10, category='Teknologi'),
            dict(title='Dasar Web API', author='Siti Rahma', isbn='ISBN-1002',
                 year=2023, price=120000, stock=5, category='Teknologi'),
            dict(title='Laskar Pelangi', author='Andrea Hirata', isbn='ISBN-2001',
                 year=2005, price=85000, stock=7, category='Novel'),
        ]
        for item in seed_books:
            if not dbsession.query(Book).filter_by(isbn=item['isbn']).first():
                category = categories[item.pop('category')]
                dbsession.add(Book(category_id=category.id, **item))


if __name__ == '__main__':
    main()
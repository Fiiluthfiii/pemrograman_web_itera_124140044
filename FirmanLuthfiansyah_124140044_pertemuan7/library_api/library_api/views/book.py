from marshmallow import ValidationError
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPNotFound, HTTPNoContent

from ..services.book import BookService
from ..services.category import CategoryService
from ..schemas.book import BookSchema, BookUpdateSchema
from .utils import get_json_body, bad_request


@view_config(route_name='api_v1.books', request_method='GET', renderer='json')
def get_books(request):
    books = BookService.get_all(request.dbsession)
    return BookSchema(many=True).dump(books)


@view_config(route_name='api_v1.books', request_method='POST', renderer='json')
def create_book(request):
    payload = get_json_body(request)
    try:
        data = BookSchema().load(payload)
    except ValidationError as err:
        raise bad_request(err.messages)

    if not CategoryService.get_by_id(request.dbsession, data['category_id']):
        raise bad_request({'category_id': ['Category not found']})

    if BookService.get_by_isbn(request.dbsession, data['isbn']):
        raise bad_request({'isbn': ['Book with this ISBN already exists']})

    book = BookService.create(request.dbsession, data)
    request.response.status = 201
    return BookSchema().dump(book)


@view_config(route_name='api_v1.book', request_method='GET', renderer='json')
def get_book(request):
    book = BookService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not book:
        raise HTTPNotFound()
    return BookSchema().dump(book)


@view_config(route_name='api_v1.book', request_method='PUT', renderer='json')
def update_book(request):
    book = BookService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not book:
        raise HTTPNotFound()

    payload = get_json_body(request)
    try:
        data = BookUpdateSchema().load(payload)
    except ValidationError as err:
        raise bad_request(err.messages)

    if 'category_id' in data:
        if not CategoryService.get_by_id(request.dbsession, data['category_id']):
            raise bad_request({'category_id': ['Category not found']})

    book = BookService.update(request.dbsession, book, data)
    return BookSchema().dump(book)


@view_config(route_name='api_v1.book', request_method='DELETE')
def delete_book(request):
    book = BookService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not book:
        raise HTTPNotFound()

    BookService.delete(request.dbsession, book)
    return HTTPNoContent()
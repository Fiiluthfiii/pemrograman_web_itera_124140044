from marshmallow import ValidationError
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPNotFound, HTTPNoContent

from ..services.category import CategoryService
from ..schemas.category import CategorySchema, CategoryUpdateSchema
from .utils import get_json_body, bad_request


@view_config(route_name='api_v1.categories', request_method='GET', renderer='json')
def get_categories(request):
    categories = CategoryService.get_all(request.dbsession)
    return CategorySchema(many=True).dump(categories)


@view_config(route_name='api_v1.categories', request_method='POST', renderer='json')
def create_category(request):
    payload = get_json_body(request)
    try:
        data = CategorySchema().load(payload)
    except ValidationError as err:
        raise bad_request(err.messages)

    if CategoryService.get_by_name(request.dbsession, data['name']):
        raise bad_request({'name': ['Category with this name already exists']})

    category = CategoryService.create(request.dbsession, data)
    request.response.status = 201
    return CategorySchema().dump(category)


@view_config(route_name='api_v1.category', request_method='GET', renderer='json')
def get_category(request):
    category = CategoryService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not category:
        raise HTTPNotFound()
    return CategorySchema().dump(category)


@view_config(route_name='api_v1.category', request_method='PUT', renderer='json')
def update_category(request):
    category = CategoryService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not category:
        raise HTTPNotFound()

    payload = get_json_body(request)
    try:
        data = CategoryUpdateSchema().load(payload)
    except ValidationError as err:
        raise bad_request(err.messages)

    new_name = data.get('name')
    if new_name and new_name != category.name:
        if CategoryService.get_by_name(request.dbsession, new_name):
            raise bad_request({'name': ['Category with this name already exists']})

    category = CategoryService.update(request.dbsession, category, data)
    return CategorySchema().dump(category)


@view_config(route_name='api_v1.category', request_method='DELETE')
def delete_category(request):
    category = CategoryService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not category:
        raise HTTPNotFound()

    # aturan bisnis: kategori yang masih punya buku tidak boleh dihapus
    if category.books:
        raise bad_request({'category': ['Cannot delete category that still has books']})

    CategoryService.delete(request.dbsession, category)
    return HTTPNoContent()
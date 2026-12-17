from pyramid.httpexceptions import HTTPBadRequest


def get_json_body(request):
    try:
        return request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})


def bad_request(errors):
    return HTTPBadRequest(json={'errors': errors})
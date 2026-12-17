def includeme(config):
    config.add_route('home', '/')
    config.add_route('api_v1.categories', '/api/v1/categories')
    config.add_route('api_v1.category', r'/api/v1/categories/{id:\d+}')
    config.add_route('api_v1.books', '/api/v1/books')
    config.add_route('api_v1.book', r'/api/v1/books/{id:\d+}')
    # Harus paling akhir: menangkap semua preflight OPTIONS
    config.add_route('cors', '/{path:.*}', request_method='OPTIONS')
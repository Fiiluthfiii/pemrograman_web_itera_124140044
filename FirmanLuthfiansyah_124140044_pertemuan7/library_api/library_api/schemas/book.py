from marshmallow import Schema, fields, validate
from .category import CategorySchema


class BookSchema(Schema):
    id = fields.Integer(dump_only=True)
    title = fields.String(required=True, validate=validate.Length(min=2, max=150))
    author = fields.String(required=True, validate=validate.Length(min=2, max=100))
    isbn = fields.String(required=True, validate=validate.Length(min=5, max=20))
    year = fields.Integer(validate=validate.Range(min=1000, max=2100), allow_none=True)
    price = fields.Float(required=True, validate=validate.Range(min=0))
    stock = fields.Integer(validate=validate.Range(min=0))
    category_id = fields.Integer(required=True)
    # data kategori ikut tampil di respons (hanya output)
    category = fields.Nested(CategorySchema(only=('id', 'name')), dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class BookUpdateSchema(Schema):
    """ISBN sengaja tidak bisa diubah."""
    title = fields.String(validate=validate.Length(min=2, max=150))
    author = fields.String(validate=validate.Length(min=2, max=100))
    year = fields.Integer(validate=validate.Range(min=1000, max=2100), allow_none=True)
    price = fields.Float(validate=validate.Range(min=0))
    stock = fields.Integer(validate=validate.Range(min=0))
    category_id = fields.Integer()
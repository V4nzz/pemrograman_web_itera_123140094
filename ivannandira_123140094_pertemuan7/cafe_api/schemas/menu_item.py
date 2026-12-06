"""Marshmallow schema untuk validasi dan serialisasi data MenuItem."""

from marshmallow import Schema, fields, validate

from .category import CategoryBriefSchema


class MenuItemSchema(Schema):
    """Schema lengkap MenuItem beserta detail kategori induknya."""

    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=2, max=120))
    sku = fields.Str(required=True, validate=validate.Length(min=4, max=50))
    description = fields.Str(
        allow_none=True,
        validate=validate.Length(max=500),
    )
    price = fields.Float(
        required=True,
        validate=validate.Range(min=0.01, error='Harga harus lebih besar dari 0.'),
    )
    stock = fields.Int(
        required=True,
        strict=True,
        validate=validate.Range(min=0, error='Stok tidak boleh bernilai negatif.'),
    )
    category_id = fields.Int(
        required=True,
        strict=True,
        validate=validate.Range(min=1, error='category_id harus bilangan bulat positif.'),
    )
    category = fields.Nested(CategoryBriefSchema, dump_only=True)
    is_active = fields.Bool(dump_default=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class MenuItemCreateSchema(MenuItemSchema):
    """Schema validasi input saat membuat MenuItem baru (POST)."""


class MenuItemUpdateSchema(Schema):
    """Schema validasi parsial saat memperbarui MenuItem (PUT, tanpa mengubah SKU)."""

    name = fields.Str(validate=validate.Length(min=2, max=120))
    description = fields.Str(allow_none=True, validate=validate.Length(max=500))
    price = fields.Float(
        validate=validate.Range(min=0.01, error='Harga harus lebih besar dari 0.')
    )
    stock = fields.Int(
        strict=True,
        validate=validate.Range(min=0, error='Stok tidak boleh bernilai negatif.'),
    )
    category_id = fields.Int(
        strict=True,
        validate=validate.Range(min=1, error='category_id harus bilangan bulat positif.'),
    )
    is_active = fields.Bool()


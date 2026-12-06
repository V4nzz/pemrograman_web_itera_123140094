"""Marshmallow schema untuk validasi dan serialisasi data Category."""

from marshmallow import Schema, fields, validate


class CategoryBriefSchema(Schema):
    """Schema ringkas Category untuk disematkan pada nested MenuItem."""

    id = fields.Int(dump_only=True)
    name = fields.Str(dump_only=True)
    slug = fields.Str(dump_only=True)


class CategoryMenuItemSummarySchema(Schema):
    """Schema ringkas MenuItem untuk daftar item di dalam detail Category."""

    id = fields.Int(dump_only=True)
    name = fields.Str(dump_only=True)
    sku = fields.Str(dump_only=True)
    price = fields.Float(dump_only=True)
    stock = fields.Int(dump_only=True)


class CategorySchema(Schema):
    """Schema lengkap Category termasuk daftar item aktif yang berelasi."""

    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=2, max=100))
    slug = fields.Str(
        required=True,
        validate=[
            validate.Length(min=2, max=100),
            validate.Regexp(
                r'^[a-z0-9-]+$',
                error='Slug hanya boleh berisi huruf kecil, angka, dan tanda hubung.',
            ),
        ],
    )
    description = fields.Str(
        allow_none=True,
        validate=validate.Length(max=500),
    )
    is_active = fields.Bool(dump_default=True)
    items = fields.Method('get_active_items', dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    def get_active_items(self, obj) -> list[dict]:
        """Mengembalikan hanya item menu aktif yang terhubung dengan kategori ini."""
        active_items = [item for item in (obj.items or []) if item.is_active]
        return CategoryMenuItemSummarySchema(many=True).dump(active_items)


class CategoryCreateSchema(CategorySchema):
    """Schema validasi input saat membuat Category baru (POST)."""


class CategoryUpdateSchema(Schema):
    """Schema validasi parsial saat memperbarui Category (PUT)."""

    name = fields.Str(validate=validate.Length(min=2, max=100))
    slug = fields.Str(
        validate=[
            validate.Length(min=2, max=100),
            validate.Regexp(
                r'^[a-z0-9-]+$',
                error='Slug hanya boleh berisi huruf kecil, angka, dan tanda hubung.',
            ),
        ]
    )
    description = fields.Str(allow_none=True, validate=validate.Length(max=500))
    is_active = fields.Bool()


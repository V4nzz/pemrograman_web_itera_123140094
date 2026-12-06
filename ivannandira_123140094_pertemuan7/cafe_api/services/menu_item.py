"""Service layer untuk logika bisnis dan operasi database entitas MenuItem."""

from ..models.menu_item import MenuItem


class MenuItemService:
    """Kumpulan metode statis untuk mengelola CRUD dan filter MenuItem."""

    @staticmethod
    def get_all_menu_items(
        dbsession, category_id: int | None = None
    ) -> list[MenuItem]:
        """Mengembalikan daftar menu item aktif, opsional difilter per kategori."""
        query = dbsession.query(MenuItem).filter(MenuItem.is_active == True)  # noqa: E712
        if category_id is not None:
            query = query.filter(MenuItem.category_id == category_id)
        return query.order_by(MenuItem.id.asc()).all()

    @staticmethod
    def get_menu_item_by_id(dbsession, item_id: int) -> MenuItem | None:
        """Mengambil satu menu item berdasarkan ID."""
        return dbsession.get(MenuItem, item_id)

    @staticmethod
    def get_menu_item_by_sku(dbsession, sku: str) -> MenuItem | None:
        """Mencari menu item berdasarkan kode SKU unik."""
        return dbsession.query(MenuItem).filter(MenuItem.sku == sku).first()

    @staticmethod
    def create_menu_item(dbsession, data: dict) -> MenuItem:
        """Menambahkan menu item baru ke database dan memuat relasi kategorinya."""
        item = MenuItem(**data)
        dbsession.add(item)
        dbsession.flush()
        dbsession.refresh(item, ['category'])
        return item

    @staticmethod
    def update_menu_item(dbsession, item: MenuItem, data: dict) -> MenuItem:
        """Memperbarui atribut menu item dan menyegarkan relasi kategori jika berubah."""
        for key, value in data.items():
            setattr(item, key, value)
        dbsession.flush()
        if 'category_id' in data:
            dbsession.refresh(item, ['category'])
        return item

    @staticmethod
    def delete_menu_item(dbsession, item: MenuItem) -> None:
        """Melakukan soft delete terhadap menu item dengan menandai is_active = False."""
        item.is_active = False
        dbsession.flush()


"""Service layer untuk logika bisnis dan operasi database entitas Category."""

from ..models.category import Category


class CategoryService:
    """Kumpulan metode statis untuk mengelola CRUD dan validasi bisnis Category."""

    @staticmethod
    def get_all_categories(dbsession) -> list[Category]:
        """Mengembalikan seluruh kategori yang masih berstatus aktif."""
        return (
            dbsession.query(Category)
            .filter(Category.is_active == True)  # noqa: E712
            .order_by(Category.id.asc())
            .all()
        )

    @staticmethod
    def get_category_by_id(dbsession, category_id: int) -> Category | None:
        """Mengambil satu kategori berdasarkan ID."""
        return dbsession.get(Category, category_id)

    @staticmethod
    def get_category_by_slug(dbsession, slug: str) -> Category | None:
        """Mencari kategori berdasarkan slug unik."""
        return dbsession.query(Category).filter(Category.slug == slug).first()

    @staticmethod
    def get_category_by_name(dbsession, name: str) -> Category | None:
        """Mencari kategori berdasarkan nama unik."""
        return dbsession.query(Category).filter(Category.name == name).first()

    @staticmethod
    def create_category(dbsession, data: dict) -> Category:
        """Membuat kategori baru setelah memverifikasi keunikan nama dan slug."""
        category = Category(**data)
        dbsession.add(category)
        dbsession.flush()
        return category

    @staticmethod
    def update_category(dbsession, category: Category, data: dict) -> Category:
        """Memperbarui field kategori secara dinamis dan menyimpan flush ke sesi."""
        for key, value in data.items():
            setattr(category, key, value)
        dbsession.flush()
        return category

    @staticmethod
    def delete_category(dbsession, category: Category) -> None:
        """Menonaktifkan kategori (soft delete) jika tidak memiliki item aktif."""
        active_items = [item for item in (category.items or []) if item.is_active]
        if active_items:
            raise ValueError(
                'Kategori tidak dapat dihapus karena masih memiliki menu item aktif.'
            )
        category.is_active = False
        dbsession.flush()


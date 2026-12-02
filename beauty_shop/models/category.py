from extensions import db


class Category(db.Model):
    """Danh mục sản phẩm 2 cấp: danh mục chính (parent_id rỗng) và danh mục con (parent_id = id danh mục chính).
    Sản phẩm thường gán vào danh mục con; chọn danh mục chính sẽ lọc ra cả sản phẩm của các danh mục con."""
    __tablename__ = "categories"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    slug = db.Column(db.String(120), nullable=False, unique=True)
    icon = db.Column(db.String(10), default="💄")  # emoji hiển thị ở khối danh mục trang chủ
    parent_id = db.Column(db.Integer, db.ForeignKey("categories.id"), nullable=True)

    products = db.relationship("Product", backref="category", lazy=True)
    children = db.relationship("Category", backref=db.backref("parent", remote_side=[id]),
                               order_by="Category.id", lazy=True)

    @property
    def full_name(self):
        """'Chăm sóc da mặt › Serum' (danh mục chính thì chỉ là tên)."""
        return f"{self.parent.name} › {self.name}" if self.parent else self.name

    def with_children_ids(self):
        """id của danh mục này và mọi danh mục con (dùng để lọc sản phẩm)."""
        return [self.id] + [c.id for c in self.children]

    def __repr__(self):
        return f"<Category {self.name}>"

from flask import Blueprint, render_template
from models import Product, Category, Voucher, SavedVoucher, Wishlist
from routes.voucher import _get_used_codes
from flask_login import current_user
from utils.branch import current_branch_id

home_bp = Blueprint("home", __name__)


def _featured_by_category(categories, per_category=8):
    """Với mỗi danh mục chính, chọn tối đa `per_category` sản phẩm nổi bật (có ảnh thật), ưu tiên hàng đang sale
    và xen kẽ giữa các danh mục con để danh sách đa dạng."""
    groups = []
    for cat in categories:
        rows = (Product.query
                .filter(Product.category_id.in_(cat.with_children_ids()), Product.image_filename.isnot(None))
                .order_by(Product.sale_price.isnot(None).desc(), Product.id.asc())
                .all())
        by_sub = {}
        for p in rows:
            by_sub.setdefault(p.category_id, []).append(p)
        picked = []
        queues = list(by_sub.values())
        while queues and len(picked) < per_category:
            nxt = []
            for q in queues:
                if len(picked) < per_category:
                    picked.append(q.pop(0))
                if q:
                    nxt.append(q)
            queues = nxt
        groups.append((cat, picked))
    return groups


@home_bp.route("/")
def index():
    categories = Category.query.filter_by(parent_id=None).order_by(Category.id).all()
    featured_groups = _featured_by_category(categories)
    # Hero: lấy 3 sản phẩm thật đại diện (nước hoa, chăm sóc tóc, dụng cụ làm đẹp) để khoe trên trang bìa
    hero_products = []
    for wanted in ("Nước hoa", "Chăm sóc cơ thể", "Dụng cụ làm đẹp"):
        for cat, items in featured_groups:
            if cat.name == wanted and items:
                hero_products.append(items[0])
    if len(hero_products) < 3:
        extra = [it for _c, items in featured_groups for it in items if it not in hero_products]
        hero_products += extra[: 3 - len(hero_products)]
    total_products = Product.query.count()
    candidate_vouchers = Voucher.for_branch(Voucher.query.filter_by(active=True), current_branch_id()).order_by(Voucher.created_at.desc()).limit(10).all()
    vouchers = [v for v in candidate_vouchers if not v.is_expired and not v.is_used_up][:3]

    saved_ids = set()
    used_codes = set()
    wishlist_ids = set()
    if current_user.is_authenticated:
        saved_ids = {
            sv.voucher_id
            for sv in SavedVoucher.query.filter_by(user_id=current_user.id).all()
        }
        used_codes = _get_used_codes(current_user.id)
        wishlist_ids = {w.product_id for w in Wishlist.query.filter_by(user_id=current_user.id).all()}

    return render_template(
        "index.html",
        featured_groups=featured_groups,
        hero_products=hero_products,
        total_products=total_products,
        categories=categories,
        vouchers=vouchers,
        saved_ids=saved_ids,
        used_codes=used_codes,
        wishlist_ids=wishlist_ids,
    )

"""Test bổ sung cho BeautyShop: bám theo các ca trong UnitTest / IntegrationTest / SystemTest.
Mỗi test có tên dạng test_<loại>_<module>_<số> để tra ngược từ file Excel.
"""
from datetime import date, datetime, timedelta

import pytest
from flask import g, has_app_context
from flask.testing import FlaskClient

from app import create_app
from config import Config
from extensions import db
from models import (CartItem, Category, ChiTietPhieuNhap, Order, OrderItem, OrderVoucher, PhieuNhap, Product,
                    Review, SavedVoucher, Supplier, User, Voucher, ChiNhanh)


class FreshUserClient(FlaskClient):
    def open(self, *args, **kwargs):
        if has_app_context():
            g.pop("_login_user", None)
        return super().open(*args, **kwargs)


class TestConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    WTF_CSRF_ENABLED = False


@pytest.fixture
def app(tmp_path):
    class Cfg(TestConfig):
        BACKUP_FOLDER = str(tmp_path / "backups")
        SYSTEM_UPLOAD_FOLDER = str(tmp_path / "sys")
    app = create_app(Cfg)
    app.test_client_class = FreshUserClient
    with app.app_context():
        branch = ChiNhanh.query.first()
        for name, email, role, bid in [("Staff", "s@t.vn", "staff", branch.id), ("Manager", "m@t.vn", "manager", branch.id),
                                       ("Cust", "c@t.vn", "customer", None), ("Cust2", "c2@t.vn", "customer", None)]:
            u = User(full_name=name, email=email, role=role, phone="0912345678", branch_id=bid)
            u.set_password("pw123456")
            db.session.add(u)
        cat, sup = Category(name="Skincare", slug="skincare"), Supplier(name="NCC A")
        db.session.add_all([cat, sup])
        db.session.flush()
        p = Product(name="Serum Vitamin C", slug="serum-vitamin-c", price=100000, category_id=cat.id,
                    supplier_id=sup.id, cost_price=60000)
        p.set_stock(branch.id, 10)
        db.session.add(p)
        db.session.commit()
        yield app


def login(app, email, password="pw123456"):
    c = app.test_client()
    assert c.post("/tai-khoan/dang-nhap", data={"email": email, "password": password}).status_code == 302
    return c


def product():
    return Product.query.first()


def customer(email="c@t.vn"):
    return User.query.filter_by(email=email).one()


def flashes(client):
    with client.session_transaction() as s:
        return [m for _, m in s.get("_flashes", [])]


def add_to_cart(client, qty=1):
    return client.post(f"/gio-hang/them/{product().id}", data={"quantity": qty})


def _v(**kw):
    """Voucher chưa lưu DB: tự điền các giá trị mặc định của cột (active, used_count, min_order_amount)."""
    kw.setdefault("discount_type", "percent")
    kw.setdefault("active", True)
    kw.setdefault("used_count", 0)
    kw.setdefault("min_order_amount", 0)
    return Voucher(**kw)


def make_voucher(code, **kw):
    kw.setdefault("discount_type", "percent")
    kw.setdefault("discount_value", 10)
    v = Voucher(code=code, **kw)
    db.session.add(v)
    db.session.commit()
    return v


def make_order(status="pending", qty=1, code="DH-X1", user="c@t.vn", **kw):
    p = product()
    o = Order(user_id=customer(user).id, code=code, receiver_name="C", receiver_phone="0912345678",
              shipping_address="x", subtotal_amount=p.price * qty, total_amount=p.price * qty, status=status, **kw)
    o.items.append(OrderItem(product_id=p.id, product_name=p.name, price=p.price, quantity=qty, cost_price=p.cost_price))
    db.session.add(o)
    db.session.commit()
    return o


REG = {"full_name": "Nguyen Van A", "email": "khachhang1@gmail.com", "phone": "0912345678",
       "password": "Tr0ngDuong9", "confirm_password": "Tr0ngDuong9"}


def register_form(app, **over):
    from forms.auth_form import RegisterForm
    data = {**REG, **over}
    with app.test_request_context("/tai-khoan/dang-ky", method="POST", data=data):
        form = RegisterForm()
        return form.validate(), form


# ============================================================ UNIT: AUTH
def test_ut_auth_04_password_7_chars_rejected():
    from utils.password_policy import password_error
    assert password_error("abc1234") is not None
    assert password_error("abcdef12") is None  # đối chứng: 8 ký tự hợp lệ


def test_ut_auth_13_gmail_local_part_5_chars_rejected(app):
    ok, form = register_form(app, email="abcde@gmail.com")
    assert not ok and any("6–30" in e for e in form.email.errors)
    ok, _ = register_form(app, email="abcdef@gmail.com")  # đối chứng: đúng 6 ký tự
    assert ok


def test_ut_auth_16_full_name_2_chars_valid(app):
    ok, form = register_form(app, full_name="An")
    assert ok and not form.full_name.errors


def test_ut_auth_17_full_name_1_char_rejected(app):
    ok, form = register_form(app, full_name="A")
    assert not ok and form.full_name.errors


def test_ut_auth_19_phone_9_digits_rejected(app):
    ok, form = register_form(app, phone="091234567")
    assert not ok and any("đúng 10 chữ số" in e for e in form.phone.errors)


def test_ut_auth_20_valid_mobile_phone():
    from utils.helpers import is_valid_vn_phone
    assert is_valid_vn_phone("0912345678") is True


def test_ut_auth_21_prefix_01_invalid():
    from utils.helpers import is_valid_vn_phone
    assert is_valid_vn_phone("0123456789") is False


# ============================================================ UNIT: VOUCHER
def test_ut_vou_01_percent_applies_at_minimum_order(app):
    v = _v(code="G25", discount_type="percent", discount_value=25, min_order_amount=2_000_000)
    ok, _, d = v.compute_discount(2_000_000, branch_id=1)
    assert ok and d == 500_000


def test_ut_vou_02_rejected_just_below_minimum(app):
    v = _v(code="G25", discount_type="percent", discount_value=25, min_order_amount=2_000_000)
    ok, msg, d = v.compute_discount(1_999_999, branch_id=1)
    assert not ok and d == 0 and "2.000.000" in msg


def test_ut_vou_03_percent_without_cap(app):
    v = _v(code="G18", discount_type="percent", discount_value=18, min_order_amount=1_000_000)
    ok, _, d = v.compute_discount(3_000_000, branch_id=1)
    assert ok and d == 540_000


def test_ut_vou_04_percent_capped_by_max_discount(app):
    v = _v(code="G10", discount_type="percent", discount_value=10, max_discount_amount=20_000, min_order_amount=50_000)
    ok, _, d = v.compute_discount(500_000, branch_id=1)
    assert ok and d == 20_000


def test_ut_vou_05_fixed_not_over_subtotal(app):
    v = _v(code="F50", discount_type="fixed", discount_value=50_000)
    ok, _, d = v.compute_discount(30_000, branch_id=1)
    assert ok and d == 30_000


def test_ut_vou_06_expired_voucher_rejected(app):
    v = _v(code="OLD", discount_value=10, expires_at=datetime.utcnow() - timedelta(days=1))
    ok, msg, d = v.compute_discount(100_000, branch_id=1)
    assert not ok and d == 0 and "hết hạn" in msg


def test_ut_vou_07_voucher_used_up(app):
    v = _v(code="ONE", discount_value=10, usage_limit=1, used_count=1)
    ok, msg, _ = v.compute_discount(100_000, branch_id=1)
    assert not ok and "hết lượt sử dụng" in msg


def test_ut_vou_08_voucher_inactive(app):
    v = _v(code="OFF", discount_value=10, active=False)
    ok, msg, _ = v.compute_discount(100_000, branch_id=1)
    assert not ok and "hiện không khả dụng" in msg


def test_ut_vou_10_one_use_per_customer(app):
    v = make_voucher("ONCE")
    o = make_order()
    db.session.add(OrderVoucher(order_id=o.id, voucher_code="ONCE", discount_amount=10_000))
    db.session.commit()
    ok, msg, _ = v.compute_discount(100_000, user_id=customer().id, branch_id=1)
    assert not ok and "1 lần" in msg
    ok2, _, _ = v.compute_discount(100_000, user_id=customer("c2@t.vn").id, branch_id=1)  # khách khác vẫn dùng được
    assert ok2


# ============================================================ UNIT: PRODUCT / ORDER / HELPER
def test_ut_prd_02_no_sale_price_uses_price(app):
    p = product()
    assert p.sale_price is None and p.final_price == 100000 and p.is_on_sale is False


def test_ut_prd_03_low_stock_at_boundary_10(app):
    p = product()
    p.stock = 10
    db.session.commit()
    assert p.is_low_stock is True


def test_ut_prd_04_not_low_stock_at_11(app):
    p = product()
    p.stock = 11
    db.session.commit()
    assert p.is_low_stock is False


def test_ut_ord_07_exchange_after_7_days_rejected(app):
    from utils.order_service import can_request
    o = make_order(status="completed", completed_at=datetime.utcnow() - timedelta(days=8))
    ok, msg = can_request(o, "exchange")
    assert not ok and "7 ngày" in msg
    o.completed_at = datetime.utcnow() - timedelta(days=6)  # đối chứng: trong hạn
    assert can_request(o, "exchange")[0] is True


def test_ut_hlp_05_receipt_code_format():
    from utils.helpers import generate_receipt_code
    from utils.timeutil import vn_now
    assert generate_receipt_code(0) == "PN" + vn_now().strftime("%Y%m%d") + "001"
    assert generate_receipt_code(11).endswith("012")


# ============================================================ INTEGRATION: AUTH / PRODUCT
def test_it_auth_05_register_duplicate_email(app):
    import re
    app.config["WTF_CSRF_ENABLED"] = True  # trang đăng ký cần csrf_token khi hiển thị lại lỗi

    def post_register(client):
        html = client.get("/tai-khoan/dang-ky").get_data(as_text=True)
        tok = re.search(r'name="csrf_token"[^>]*value="([^"]+)"', html).group(1)
        return client.post("/tai-khoan/dang-ky", data={**REG, "csrf_token": tok})

    c = app.test_client()
    before = User.query.count()
    assert post_register(c).status_code == 302 and User.query.count() == before + 1
    r = post_register(c)  # cùng client: app context dùng chung nên token CSRF được cache trong g
    assert r.status_code == 200 and "Email này đã được đăng ký." in r.get_data(as_text=True)
    assert User.query.count() == before + 1


def test_it_prd_03_search_by_keyword(app):
    sup = Supplier.query.first()
    db.session.add(Product(name="Son kem lì Romand", slug="son-kem-li-romand", price=150000,
                           category_id=Category.query.first().id, supplier_id=sup.id))
    db.session.commit()
    html = app.test_client().get("/san-pham/?q=serum").get_data(as_text=True)
    assert "Serum Vitamin C" in html and "Son kem lì Romand" not in html


def test_it_prd_04_suggest_needs_2_chars(app):
    c = app.test_client()
    assert c.get("/san-pham/goi-y?q=s").get_json() == []
    data = c.get("/san-pham/goi-y?q=se").get_json()
    assert 1 <= len(data) <= 8 and data[0]["name"] == "Serum Vitamin C" and data[0]["price"] == 100000


# ============================================================ INTEGRATION: CART
def test_it_cart_04_negative_quantity_rejected(app):
    c = login(app, "c@t.vn")
    add_to_cart(c, -1)
    db.session.expire_all()
    assert CartItem.query.filter_by(user_id=customer().id).count() == 0, "giỏ không được chứa dòng số lượng âm"


def test_it_cart_05_update_to_zero_removes_line(app):
    c = login(app, "c@t.vn")
    add_to_cart(c, 2)
    item = CartItem.query.filter_by(user_id=customer().id).one()
    c.post(f"/gio-hang/cap-nhat/{item.id}", data={"quantity": 0})
    db.session.expire_all()
    assert CartItem.query.filter_by(user_id=customer().id).count() == 0


def test_it_cart_06_update_over_stock_rejected(app):
    c = login(app, "c@t.vn")
    add_to_cart(c, 2)
    item = CartItem.query.filter_by(user_id=customer().id).one()
    c.post(f"/gio-hang/cap-nhat/{item.id}", data={"quantity": 50})  # tồn chỉ có 10
    db.session.expire_all()
    assert CartItem.query.get(item.id).quantity <= 10, "số lượng trong giỏ không được vượt tồn kho"


def test_it_cart_07_remove_item_message(app):
    c = login(app, "c@t.vn")
    add_to_cart(c, 1)
    item = CartItem.query.filter_by(user_id=customer().id).one()
    c.post(f"/gio-hang/xoa/{item.id}")
    assert "Đã xóa sản phẩm khỏi giỏ hàng." in flashes(c)
    db.session.expire_all()
    assert CartItem.query.count() == 0


def test_it_cart_08_cannot_touch_other_users_cart(app):
    a = login(app, "c@t.vn")
    add_to_cart(a, 1)
    item = CartItem.query.filter_by(user_id=customer().id).one()
    b = login(app, "c2@t.vn")
    assert b.post(f"/gio-hang/xoa/{item.id}").status_code == 404
    assert b.post(f"/gio-hang/cap-nhat/{item.id}", data={"quantity": 5}).status_code == 404
    db.session.expire_all()
    assert CartItem.query.get(item.id).quantity == 1


# ============================================================ INTEGRATION: VOUCHER
def _cart_100k(app):
    c = login(app, "c@t.vn")
    add_to_cart(c, 1)  # 100.000đ
    return c


def test_it_vou_01_apply_valid_voucher(app):
    make_voucher("TRU5K", discount_type="fixed", discount_value=5000)
    c = _cart_100k(app)
    j = c.post("/don-hang/ap-dung-voucher", data={"voucher_code": "tru5k"},
               headers={"X-Requested-With": "XMLHttpRequest"}).get_json()
    assert j["ok"] is True
    assert 95000 in j.values() or any(v == 95000 for v in j.values() if isinstance(v, int)), j


def test_it_vou_02_unknown_code(app):
    c = _cart_100k(app)
    j = c.post("/don-hang/ap-dung-voucher", data={"voucher_code": "KHONGCO"},
               headers={"X-Requested-With": "XMLHttpRequest"}).get_json()
    assert j["ok"] is False and "Mã voucher không tồn tại." in j["message"]


def test_it_vou_04_max_5_codes(app):
    for i in range(6):
        make_voucher(f"V{i}", discount_type="fixed", discount_value=1000)
    c = _cart_100k(app)
    hdr = {"X-Requested-With": "XMLHttpRequest"}
    for i in range(5):
        assert c.post("/don-hang/ap-dung-voucher", data={"voucher_code": f"V{i}"}, headers=hdr).get_json()["ok"]
    j = c.post("/don-hang/ap-dung-voucher", data={"voucher_code": "V5"}, headers=hdr).get_json()
    assert j["ok"] is False and "tối đa 5 mã" in j["message"]


def test_it_vou_05_same_code_not_applied_twice(app):
    make_voucher("TRU5K", discount_type="fixed", discount_value=5000)
    c = _cart_100k(app)
    hdr = {"X-Requested-With": "XMLHttpRequest"}
    assert c.post("/don-hang/ap-dung-voucher", data={"voucher_code": "TRU5K"}, headers=hdr).get_json()["ok"]
    j = c.post("/don-hang/ap-dung-voucher", data={"voucher_code": "TRU5K"}, headers=hdr).get_json()
    assert j["ok"] is False and "Mã TRU5K đã được áp dụng rồi." in j["message"]


def test_it_vou_06_remove_one_and_clear_all(app):
    make_voucher("A1", discount_type="fixed", discount_value=5000)
    make_voucher("A2", discount_type="fixed", discount_value=3000)
    c = _cart_100k(app)
    hdr = {"X-Requested-With": "XMLHttpRequest"}
    for code in ("A1", "A2"):
        c.post("/don-hang/ap-dung-voucher", data={"voucher_code": code}, headers=hdr)
    c.post("/don-hang/go-voucher/A1", headers=hdr)
    with c.session_transaction() as s:
        assert [x for v in s.values() if isinstance(v, list) for x in v if x in ("A1", "A2")] == ["A2"]
    c.post("/don-hang/go-tat-ca-voucher", headers=hdr)
    with c.session_transaction() as s:
        assert not any(x in ("A1", "A2") for v in s.values() if isinstance(v, list) for x in v)


def test_it_vou_07_save_voucher_to_wallet(app):
    v = make_voucher("LUU10")
    c = login(app, "c@t.vn")
    c.post(f"/voucher/luu/{v.id}")
    db.session.expire_all()
    assert SavedVoucher.query.filter_by(user_id=customer().id, voucher_id=v.id).count() == 1
    assert "LUU10" in c.get("/voucher/cua-toi").get_data(as_text=True)


# ============================================================ INTEGRATION: CHECKOUT
SHIP = {"receiver_name": "Lan", "receiver_phone": "0912345678", "shipping_address": "12 Trần Phú, Hà Nội",
        "payment_method": "cod"}


def test_it_chk_02_empty_cart_redirects(app):
    c = login(app, "c@t.vn")
    r = c.get("/don-hang/thanh-toan")
    assert r.status_code == 302 and "/san-pham" in r.headers["Location"]
    assert "Giỏ hàng của bạn đang trống." in flashes(c)


def test_it_chk_03_missing_receiver_name(app):
    c = _cart_100k(app)
    r = c.post("/don-hang/thanh-toan", data={**SHIP, "receiver_name": ""})
    assert "Vui lòng điền đầy đủ thông tin giao hàng." in r.get_data(as_text=True)
    assert Order.query.count() == 0


def test_it_chk_04_bad_receiver_phone(app):
    c = _cart_100k(app)
    r = c.post("/don-hang/thanh-toan", data={**SHIP, "receiver_phone": "0123456789"})
    assert "Số điện thoại người nhận không đúng định dạng VN" in r.get_data(as_text=True)
    assert Order.query.count() == 0


def test_it_chk_05_stock_gone_before_payment(app):
    c = login(app, "c@t.vn")
    add_to_cart(c, 6)
    product().stock = 2  # người khác mua gần hết trong lúc khách điền form
    db.session.commit()
    r = c.post("/don-hang/thanh-toan", data=SHIP)
    assert r.status_code == 302 and "/gio-hang" in r.headers["Location"]
    db.session.expire_all()
    assert Order.query.count() == 0 and product().stock >= 0


def test_it_chk_07_voucher_applied_on_order(app):
    v = make_voucher("GIAM10", discount_type="percent", discount_value=10)
    c = _cart_100k(app)
    c.post("/don-hang/ap-dung-voucher", data={"voucher_code": "GIAM10"})
    assert c.post("/don-hang/thanh-toan", data=SHIP).status_code == 302
    db.session.expire_all()
    o = Order.query.one()
    assert o.discount_amount == 10_000 and o.total_amount == 90_000
    assert db.session.get(Voucher, v.id).used_count == 1


def test_it_chk_08_bank_transfer_without_payos(app, monkeypatch):
    from utils import payos_service
    monkeypatch.setattr(payos_service, "is_enabled", lambda: False)
    c = _cart_100k(app)
    r = c.post("/don-hang/thanh-toan", data={**SHIP, "payment_method": "bank_transfer"})
    assert "Chuyển khoản hiện chưa khả dụng" in r.get_data(as_text=True)
    assert Order.query.count() == 0


# ============================================================ INTEGRATION: ORDER
def test_it_ord_04_reason_too_short(app):
    o = make_order()
    c = login(app, "c@t.vn")
    c.post(f"/don-hang/yeu-cau/{o.code}", data={"request_type": "cancel", "reason": "hi"})
    assert "Vui lòng nhập lý do (ít nhất 5 ký tự)." in flashes(c)
    db.session.expire_all()
    assert Order.query.get(o.id).request_status is None


def test_it_ord_05_rate_driver_after_delivery(app):
    from utils.order_service import change_order_status
    from utils.shipping import advance_shipment
    staff = User.query.filter_by(email="s@t.vn").one()
    o = make_order(status="confirmed")
    assert change_order_status(o, "shipping", staff)[0]
    for step in ("picked_up", "in_transit", "out_for_delivery", "delivered"):
        assert advance_shipment(o, step, staff)[0], step
    c = login(app, "c@t.vn")
    c.post(f"/don-hang/danh-gia-tai-xe/{o.code}", data={"stars": "5", "comment": "giao nhanh"})
    db.session.expire_all()
    assert Order.query.get(o.id).shipment.driver_rating == 5


def test_it_ord_06_cancel_cod_or_unpaid_bank_needs_no_refund(app):
    """Hủy đơn COD hoặc đơn chuyển khoản chưa thu tiền: không mở yêu cầu hoàn tiền."""
    from utils.order_service import change_order_status
    staff = User.query.filter_by(email="s@t.vn").one()
    o1 = make_order(code="DH-R1")
    assert change_order_status(o1, "cancelled", staff)[0] and o1.refund_status is None
    o2 = make_order(code="DH-R2", payment_method="bank_transfer", is_paid=False)
    assert change_order_status(o2, "cancelled", staff)[0] and o2.refund_status is None


# ============================================================ INTEGRATION: REVIEW
def test_it_rev_01_cannot_review_without_receiving(app):
    c = login(app, "c@t.vn")
    c.post("/san-pham/serum-vitamin-c/danh-gia", data={"rating": 5, "comment": "Rất tốt"})
    assert any("cần nhận được sản phẩm" in m for m in flashes(c))
    assert Review.query.count() == 0


# ============================================================ SYSTEM
def test_st_flow_01_cod_order_end_to_end(app):
    """Khách đặt COD -> nhân viên xác nhận, giao -> vận đơn tới Giao thành công -> khách thấy Hoàn thành."""
    from utils.shipping import advance_shipment
    c = _cart_100k(app)
    assert c.post("/don-hang/thanh-toan", data=SHIP).status_code == 302
    o = Order.query.one()
    assert o.status == "pending" and product().stock == 9
    staff = login(app, "s@t.vn")
    staff.post(f"/admin/don-hang/cap-nhat/{o.id}", data={"status": "confirmed"})
    staff.post(f"/admin/don-hang/cap-nhat/{o.id}", data={"status": "shipping"})
    db.session.expire_all()
    o = Order.query.one()
    assert o.status == "shipping"
    actor = User.query.filter_by(email="s@t.vn").one()
    for step in ("picked_up", "in_transit", "out_for_delivery", "delivered"):
        assert advance_shipment(o, step, actor)[0], step
    db.session.expire_all()
    o = Order.query.one()
    assert o.status == "completed" and o.is_paid is True and product().stock == 9
    assert "Hoàn thành" in c.get(f"/don-hang/chi-tiet/{o.code}").get_data(as_text=True)


def test_st_shop_03_ajax_add_updates_cart_count(app):
    c = login(app, "c@t.vn")
    hdr = {"X-Requested-With": "XMLHttpRequest"}
    j = c.post(f"/gio-hang/them/{product().id}", data={"quantity": 1}, headers=hdr).get_json()
    assert j["ok"] and j["cart_count"] == 1
    j = c.post(f"/gio-hang/them/{product().id}", data={"quantity": 2}, headers=hdr).get_json()
    assert j["cart_count"] == 3


def test_st_shop_05_wishlist_toggle(app):
    c = login(app, "c@t.vn")
    pid = product().id
    c.post(f"/yeu-thich/toggle/{pid}")
    assert "/san-pham/serum-vitamin-c" in c.get("/yeu-thich/").get_data(as_text=True)
    c.post(f"/yeu-thich/toggle/{pid}")
    assert "/san-pham/serum-vitamin-c" not in c.get("/yeu-thich/").get_data(as_text=True)


def test_st_chk_01_two_vouchers_cod_checkout(app):
    make_voucher("COMBO5K", discount_type="fixed", discount_value=5000)
    make_voucher("SALE10P", discount_type="percent", discount_value=10)
    c = _cart_100k(app)
    for code in ("COMBO5K", "SALE10P"):
        c.post("/don-hang/ap-dung-voucher", data={"voucher_code": code})
    assert c.post("/don-hang/thanh-toan", data=SHIP).status_code == 302
    db.session.expire_all()
    o = Order.query.one()
    assert o.discount_amount == 15_000 and o.total_amount == 85_000
    assert {v.voucher_code for v in OrderVoucher.query.all()} == {"COMBO5K", "SALE10P"}
    assert all(Voucher.query.filter_by(code=k).one().used_count == 1 for k in ("COMBO5K", "SALE10P"))


def test_st_chk_04_customer_sees_shipment_timeline(app):
    from utils.order_service import change_order_status
    from utils.shipping import advance_shipment
    staff = User.query.filter_by(email="s@t.vn").one()
    o = make_order(status="confirmed")
    change_order_status(o, "shipping", staff)
    advance_shipment(o, "picked_up", staff)
    advance_shipment(o, "in_transit", staff)
    html = login(app, "c@t.vn").get(f"/don-hang/chi-tiet/{o.code}").get_data(as_text=True)
    assert "Đơn vị vận chuyển đã lấy hàng" in html and "Đơn hàng đã đến trạm trung chuyển" in html


def test_st_stock_02_expired_goods_are_not_sellable(app):
    """Tồn 10, trong đó lô 6 cái đã hết hạn -> chỉ bán được 4."""
    p, b = product(), ChiNhanh.query.first()
    rc = PhieuNhap(code="PN-EXP", supplier_id=p.supplier_id, created_by_id=customer().id, branch_id=b.id, status="completed")
    rc.items.append(ChiTietPhieuNhap(product_id=p.id, quantity=6, received_quantity=6, import_price=60000,
                                     expiry_date=date.today() - timedelta(days=1), remaining_quantity=6))
    db.session.add(rc)
    db.session.commit()
    c = login(app, "c@t.vn")
    add_to_cart(c, 5)
    assert CartItem.query.count() == 0 and any("Chỉ còn 4" in m for m in flashes(c))
    add_to_cart(c, 4)
    assert CartItem.query.filter_by(user_id=customer().id).one().quantity == 4

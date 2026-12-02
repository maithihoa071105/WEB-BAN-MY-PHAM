"""Kiểm thử bổ sung theo 3 kỹ thuật thiết kế test, mỗi phần ghi rõ kỹ thuật dùng:

  A. Phân vùng tương đương (Equivalence Partitioning - EP)
  B. Phân tích giá trị biên (Boundary Value Analysis - BVA)
  C. Bảng quyết định (Decision Table - DT) + kiểm thử chuyển trạng thái

Dùng chung fixture `app`, `login`, `make_order` với tests/test_roles.py.
Chạy:  pytest tests/test_design_techniques.py -v
"""
from datetime import date, datetime, timedelta

import pytest

from extensions import db
from models import Order, Product, User, Voucher
from utils import inventory
from utils import order_service
from utils.helpers import is_valid_vn_phone
from utils.password_policy import MIN_LENGTH, password_error
from tests.test_roles import app, login, make_order  # noqa: F401  (fixture dùng chung)


# =====================================================================================================
# A. PHÂN VÙNG TƯƠNG ĐƯƠNG
# =====================================================================================================

# --- A1. Mật khẩu: mỗi dòng là đại diện của một lớp tương đương ---
@pytest.mark.parametrize("pw, lop", [
    ("", "rỗng"),
    ("Ab1", "quá ngắn (< 8)"),
    ("abcdefgh", "đủ dài, chỉ có chữ"),
    ("98765432", "đủ dài, chỉ có số (không nằm trong danh sách phổ biến)"),
    ("Matkhau123", "đủ dài, có chữ + số nhưng là mật khẩu phổ biến"),
    ("ADMIN123", "mật khẩu phổ biến, khác hoa/thường"),
])
def test_ep_password_invalid_classes(pw, lop):
    assert password_error(pw) is not None, lop


@pytest.mark.parametrize("pw", ["Tr0ngDuong9", "abcdef12", "12345678a", "Sh0p#Beauty!"])
def test_ep_password_valid_classes(pw):
    assert password_error(pw) is None


def test_ep_password_equal_to_email_local_part_is_invalid_class():
    assert password_error("nguyenvan1", "nguyenvan1@gmail.com") is not None
    assert password_error("nguyenvan1", "khac@gmail.com") is None


# --- A2. Số điện thoại di động VN ---
@pytest.mark.parametrize("phone", ["0912345678", "0322345678", "0521234567", "0701234567", "0811234567",
                                   "  0912345678  "])
def test_ep_phone_valid_classes(phone):
    assert is_valid_vn_phone(phone) is True


@pytest.mark.parametrize("phone, lop", [
    ("", "rỗng"),
    (None, "None"),
    ("091234567a", "chứa chữ"),
    ("0212345678", "đầu số cố định 02x"),
    ("1912345678", "không bắt đầu bằng 0"),
    ("0312345678", "đầu số 031 không tồn tại"),
    ("0801234567", "đầu số 080 không tồn tại"),
])
def test_ep_phone_invalid_classes(phone, lop):
    assert not is_valid_vn_phone(phone), lop


# --- A3. Voucher: mỗi lớp lỗi một thông báo riêng ---
def _voucher(**kw):
    base = dict(code="T", discount_type="percent", discount_value=10, min_order_amount=0,
                used_count=0, active=True)
    base.update(kw)
    return Voucher(**base)


@pytest.mark.parametrize("kw, expect_ok", [
    ({}, True),                                                  # lớp: voucher hợp lệ
    ({"active": False}, False),                                  # lớp: bị tắt
    ({"expires_at": datetime(2000, 1, 1)}, False),               # lớp: hết hạn
    ({"usage_limit": 3, "used_count": 3}, False),                # lớp: hết lượt
    ({"min_order_amount": 10**9}, False),                        # lớp: chưa đủ đơn tối thiểu
])
def test_ep_voucher_validity_classes(kw, expect_ok):
    ok, _msg, discount = _voucher(**kw).compute_discount(100_000, branch_id=1)
    assert ok is expect_ok
    assert (discount > 0) is expect_ok


# =====================================================================================================
# B. PHÂN TÍCH GIÁ TRỊ BIÊN  (min-1, min, min+1 / max-1, max, max+1)
# =====================================================================================================

# --- B1. Độ dài mật khẩu, biên dưới = 8 ---
@pytest.mark.parametrize("length, ok", [(MIN_LENGTH - 1, False), (MIN_LENGTH, True), (MIN_LENGTH + 1, True)])
def test_bva_password_length(length, ok):
    pw = "a1" + "x" * (length - 2)  # luôn có chữ + số, chỉ đổi độ dài
    assert len(pw) == length
    assert (password_error(pw) is None) is ok


# --- B2. Hạn dùng tối thiểu khi nhập kho, biên = 30 ngày ---
@pytest.fixture
def fixed_today(monkeypatch):
    today = date(2026, 6, 15)
    monkeypatch.setattr(inventory, "vn_now", lambda: datetime(2026, 6, 15, 10, 0))
    return today


@pytest.mark.parametrize("days, ok", [(-1, False), (0, False), (29, False), (30, True), (31, True)])
def test_bva_receipt_shelf_life(fixed_today, days, ok):
    err = inventory.shelf_life_error(fixed_today + timedelta(days=days), "SP")
    assert (err is None) is ok


def test_bva_receipt_shelf_life_none_is_not_checked(fixed_today):
    assert inventory.shelf_life_error(None, "SP") is None


# --- B3. Hạn voucher: đúng thời điểm hiện tại (so sánh "<" nên chưa hết hạn) ---
@pytest.fixture
def fixed_now(monkeypatch):
    now = datetime(2026, 6, 15, 10, 0, 0)
    import models.voucher as vmod
    monkeypatch.setattr(vmod, "vn_now", lambda: now)
    return now


@pytest.mark.parametrize("delta_s, expired", [(-1, True), (0, False), (1, False)])
def test_bva_voucher_expiry(fixed_now, delta_s, expired):
    v = _voucher(expires_at=fixed_now + timedelta(seconds=delta_s))
    assert v.is_expired is expired


# --- B4. Đơn tối thiểu của voucher = 100.000đ ---
@pytest.mark.parametrize("subtotal, ok", [(99_999, False), (100_000, True), (100_001, True)])
def test_bva_voucher_min_order(subtotal, ok):
    got, _msg, _d = _voucher(min_order_amount=100_000).compute_discount(subtotal, branch_id=1)
    assert got is ok


# --- B5. Số lượt dùng tối đa = 5 ---
@pytest.mark.parametrize("used, ok", [(4, True), (5, False), (6, False)])
def test_bva_voucher_usage_limit(used, ok):
    got, _msg, _d = _voucher(usage_limit=5, used_count=used).compute_discount(100_000, branch_id=1)
    assert got is ok


# --- B6. Trần giảm giá và giảm không vượt tổng đơn ---
def test_bva_voucher_discount_cap_and_not_over_subtotal():
    v = _voucher(discount_value=50, max_discount_amount=20_000)
    assert v.compute_discount(40_000, branch_id=1)[2] == 20_000   # đúng bằng trần
    assert v.compute_discount(39_999, branch_id=1)[2] == 19_999   # dưới trần 1 đơn vị
    assert v.compute_discount(40_002, branch_id=1)[2] == 20_000   # vượt trần -> bị chặn
    fixed = _voucher(discount_type="fixed", discount_value=50_000)
    assert fixed.compute_discount(30_000, branch_id=1)[2] == 30_000  # không giảm quá tổng tiền


# --- B7. Bán tại quầy: tồn = 5 -> mua 0 / 5 / 6 (biên trên = tồn kho) ---
def _counter_sale(app, qty):
    p = Product.query.first()
    return login(app, "s@t.vn").post("/admin/ban-hang", data={
        "product_id": [p.id], "quantity": [str(qty)], "payment_method": "cash"})


def test_bva_counter_sale_qty_equal_to_stock_is_accepted(app):
    assert Product.query.first().stock == 5
    _counter_sale(app, 5)
    db.session.expire_all()
    assert Order.query.count() == 1 and Product.query.first().stock == 0


def test_bva_counter_sale_qty_stock_plus_one_is_rejected(app):
    _counter_sale(app, 6)
    db.session.expire_all()
    assert Order.query.count() == 0 and Product.query.first().stock == 5


def test_bva_counter_sale_qty_zero_is_rejected(app):
    _counter_sale(app, 0)
    db.session.expire_all()
    assert Order.query.count() == 0 and Product.query.first().stock == 5


# --- B8. Múi giờ: 23:59:59 giờ VN và 00:00:00 hôm sau thuộc hai ngày khác nhau ---
def test_bva_vn_day_boundary():
    from utils.timeutil import vn_midnight_utc
    midnight = vn_midnight_utc(date(2026, 10, 18))
    assert midnight == datetime(2026, 10, 17, 17, 0)  # 00:00 ngày 18/10 (VN) = 17:00 ngày 17/10 (UTC)
    from utils.timeutil import vn_dt_filter
    assert vn_dt_filter(midnight) == "18/10/2026 00:00"
    assert vn_dt_filter(midnight - timedelta(seconds=1)) == "17/10/2026 23:59"


# =====================================================================================================
# C. BẢNG QUYẾT ĐỊNH + CHUYỂN TRẠNG THÁI
# =====================================================================================================

def _staff():
    return User.query.filter_by(email="s@t.vn").one()


def _order_with(app, status, method, paid):
    o = make_order(app, status=status)
    o.payment_method, o.is_paid = method, paid
    db.session.commit()
    return o


# --- C1. Bảng quyết định: hủy đơn có phải mở yêu cầu hoàn tiền không?
#     Điều kiện: phương thức thanh toán, đã thu tiền chưa  ->  Hành động: refund_status
#
#       | Quy tắc | Phương thức    | Đã thu | Hoàn tiền       |
#       |   R1    | COD            | Chưa   | Không           |
#       |   R2    | COD            | Rồi    | Không           |
#       |   R3    | Chuyển khoản   | Chưa   | Không           |
#       |   R4    | Chuyển khoản   | Rồi    | Có (pending)    |
@pytest.mark.parametrize("method, paid, refund", [
    ("cod", False, None),
    ("cod", True, None),
    ("bank_transfer", False, None),
    ("bank_transfer", True, "pending"),
], ids=["R1-cod-chua-thu", "R2-cod-da-thu", "R3-ck-chua-thu", "R4-ck-da-thu"])
def test_dt_cancel_refund_decision(app, method, paid, refund):
    o = _order_with(app, "confirmed", method, paid)
    ok, _ = order_service.change_order_status(o, "cancelled", _staff())
    assert ok
    assert o.refund_status == refund
    assert (o.refund_amount == o.total_amount) if refund else (not o.refund_amount)


# --- C2. Bảng quyết định: đơn đang "đã xác nhận" có được chuyển sang "đang giao" không?
#       | Quy tắc | Phương thức  | Đã thu | Cho giao? |
#       |   R1    | COD          | Chưa   | Có        |
#       |   R2    | Chuyển khoản | Chưa   | KHÔNG     |
#       |   R3    | Chuyển khoản | Rồi    | Có        |
@pytest.mark.parametrize("method, paid, allowed", [
    ("cod", False, True),
    ("bank_transfer", False, False),
    ("bank_transfer", True, True),
], ids=["R1-cod", "R2-ck-chua-thu", "R3-ck-da-thu"])
def test_dt_ship_requires_payment_for_bank_transfer(app, method, paid, allowed):
    o = _order_with(app, "confirmed", method, paid)
    ok, _ = order_service.change_order_status(o, "shipping", _staff())
    assert ok is allowed
    assert o.status == ("shipping" if allowed else "confirmed")


# --- C3. Kiểm thử chuyển trạng thái: ma trận 5x5 (viết tay, KHÔNG suy ra từ ALLOWED_TRANSITIONS
#     để test không bị tự đúng). Chỉ đi tiến hoặc hủy; completed/cancelled là trạng thái cuối.
STATES = ["pending", "confirmed", "shipping", "completed", "cancelled"]
VALID = {
    ("pending", "confirmed"), ("pending", "cancelled"),
    ("confirmed", "shipping"), ("confirmed", "cancelled"),
    ("shipping", "completed"), ("shipping", "cancelled"),
}


@pytest.mark.parametrize("src", STATES)
@pytest.mark.parametrize("dst", STATES)
def test_state_transition_matrix(app, src, dst):
    o = _order_with(app, src, "cod", False)
    ok, _ = order_service.change_order_status(o, dst, _staff(), via_shipment=True)
    assert ok is ((src, dst) in VALID), f"{src} -> {dst}"
    assert o.status == (dst if (src, dst) in VALID else src)


# --- C4. Đơn online không được "hoàn thành" thủ công, chỉ qua vận đơn (via_shipment) ---
def test_dt_online_order_cannot_complete_without_shipment(app):
    o = _order_with(app, "shipping", "cod", False)
    ok, _ = order_service.change_order_status(o, "completed", _staff())  # via_shipment=False
    assert ok is False and o.status == "shipping"
    ok, _ = order_service.change_order_status(o, "completed", _staff(), via_shipment=True)
    assert ok is True and o.status == "completed" and o.is_paid is True  # COD hoàn thành -> coi là đã thu tiền

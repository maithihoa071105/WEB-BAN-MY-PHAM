"""
Script tạo dữ liệu mẫu: 1 tài khoản admin, 6 danh mục chính + 38 danh mục con mỹ phẩm, 5 nhà cung cấp, và 87 sản phẩm.
Dữ liệu sản phẩm nằm trong sample_data.py. Ảnh sản phẩm lấy từ static/images/products/ (ảnh minh họa tạo bằng
scripts/generate_product_images.py; có thể thay bằng ảnh thật hoặc upload ở trang quản trị).

Chạy: python seed.py
"""
from app import create_app
from extensions import db
from models import (User, Category, Supplier, Product, Voucher, Review, PhieuNhap, ChiTietPhieuNhap,
                    Order, OrderItem, ChiNhanh)
from utils.helpers import slugify
from sample_data import (CATEGORY_DEFS, SUBCATEGORY_DEFS, SUPPLIER_DEFS, SAMPLE_PRODUCTS, SAMPLE_REVIEWS, SAMPLE_ORDERS,
                         SAMPLE_RECEIPT_PENDING, SAMPLE_RECEIPT_DONE, image_name)
from datetime import datetime, timedelta

app = create_app()


def placeholder_image(slug):
    return f"https://picsum.photos/seed/{slug}/400/400"


OLD_BRANCH_NAMES = {"Chi nhánh 1", "Chi nhánh Quận 1", "Chi nhánh Thủ Đức", "Chi nhánh Bình Thạnh"}

with app.app_context():
    db.create_all()

    # --- 3 chi nhánh ---
    branch_defs = [
        ("CN01", "Chi nhánh Hà Nội", "25 Tràng Tiền, Hoàn Kiếm, Hà Nội", "02438881111"),
        ("CN02", "Chi nhánh TP.HCM", "12 Nguyễn Huệ, Quận 1, TP.HCM", "02838882222"),
        ("CN03", "Chi nhánh Nam Định", "88 Trần Hưng Đạo, TP. Nam Định, Nam Định", "02283883333"),
    ]
    branches = {}
    for code, bname, addr, bphone in branch_defs:
        b = ChiNhanh.query.filter_by(code=code).first()
        if not b:
            b = ChiNhanh(code=code, name=bname, address=addr, phone=bphone, is_active=True)
            db.session.add(b)
            db.session.flush()
        elif b.name in OLD_BRANCH_NAMES:  # CSDL cũ dùng tên mẫu cũ -> đổi sang tên mới (không đè tên người dùng tự đặt)
            b.name, b.address, b.phone = bname, addr, bphone
        branches[code] = b
    b1, b2, b3 = branches["CN01"], branches["CN02"], branches["CN03"]

    # --- Tài khoản admin ---
    if not User.query.filter_by(email="admin@gmail.com").first():
        admin = User(
            full_name="Quản trị viên",
            email="admin@gmail.com",
            phone="0900000000",
            role="admin",
        )
        admin.set_password("admin123")
        db.session.add(admin)
        print("Đã tạo tài khoản admin: admin@gmail.com / admin123")

    # --- Quản lý chuỗi + quản lý chi nhánh + nhân viên mẫu ---
    for name, email, phone, role, pw, branch in [
        ("Trần Quản Lý Chuỗi", "quanlychuoi@beautyshop.vn", "0900000001", "chain_manager", "quanly123", None),
        ("Nguyễn Quản Lý", "quanly@beautyshop.vn", "0901111111", "manager", "quanly123", b1),
        ("Trần Nhân Viên", "nhanvien@beautyshop.vn", "0902222222", "staff", "nhanvien123", b1),
        ("Lê Nhân Viên 2", "nhanvien2@beautyshop.vn", "0903333333", "staff", "nhanvien123", b1),
        ("Phạm Quản Lý Thủ Đức", "quanly2@beautyshop.vn", "0904444444", "manager", "quanly123", b2),
        ("Hoàng Nhân Viên 3", "nhanvien3@beautyshop.vn", "0905555555", "staff", "nhanvien123", b2),
        ("Vũ Nhân Viên 4", "nhanvien4@beautyshop.vn", "0906666666", "staff", "nhanvien123", b2),
        ("Đặng Quản Lý Bình Thạnh", "quanly3@beautyshop.vn", "0907777777", "manager", "quanly123", b3),
        ("Bùi Nhân Viên 5", "nhanvien5@beautyshop.vn", "0908888888", "staff", "nhanvien123", b3),
        ("Ngô Nhân Viên 6", "nhanvien6@beautyshop.vn", "0909999999", "staff", "nhanvien123", b3),
    ]:
        if not User.query.filter_by(email=email).first():
            u = User(full_name=name, email=email, phone=phone, role=role, branch_id=branch.id if branch else None)
            u.set_password(pw)
            db.session.add(u)
            print(f"Đã tạo tài khoản {role}: {email} / {pw}")

    # --- Danh mục (kèm icon emoji) ---
    category_defs = CATEGORY_DEFS
    categories = {}
    for name, icon in category_defs:  # danh mục chính
        cat = Category.query.filter_by(name=name).first()
        if not cat:
            cat = Category(name=name, slug=slugify(name), icon=icon)
            db.session.add(cat)
            db.session.flush()
        else:
            cat.icon = icon
        categories[name] = cat
    for name, parent_name in SUBCATEGORY_DEFS:  # danh mục con (gán sản phẩm vào đây)
        cat = Category.query.filter_by(name=name).first()
        if not cat:
            cat = Category(name=name, slug=slugify(name), icon=categories[parent_name].icon, parent_id=categories[parent_name].id)
            db.session.add(cat)
            db.session.flush()
        else:
            cat.parent_id = categories[parent_name].id
        categories[name] = cat

    # --- Nhà cung cấp ---
    supplier_defs = SUPPLIER_DEFS
    suppliers = {}
    for s in supplier_defs:
        supplier = Supplier.query.filter_by(name=s["name"]).first()
        if not supplier:
            supplier = Supplier(**s)
            db.session.add(supplier)
            db.session.flush()
        suppliers[s["name"]] = supplier

    # --- Sản phẩm mẫu: (tên, danh mục, giá gốc, giá sale hoặc None, tồn kho, mô tả, nhà cung cấp) -> xem sample_data.py ---
    sample_products = SAMPLE_PRODUCTS

    for name, cat_name, price, sale_price, stock, desc, supplier_name in sample_products:
        image_file = image_name(name)
        slug = slugify(name)
        existing = Product.query.filter_by(slug=slug).first()
        if not existing:
            product = Product(
                name=name,
                slug=slug,
                description=desc,
                price=price,
                sale_price=sale_price,
                category_id=categories[cat_name].id,
                supplier_id=suppliers[supplier_name].id if supplier_name else None,
                image_filename=image_file,  # ảnh nằm ở static/images/products/ (None -> ảnh mặc định no-image.png)
                image_source="default",
                cost_price=int(price * 0.65 / 500) * 500,  # giá vốn mẫu ~65% giá bán
            )
            # Tồn kho riêng từng chi nhánh: Quận 1 là chi nhánh lớn nhất, Thủ Đức và Bình Thạnh ít hơn một chút
            product.set_stock(b1.id, stock)
            product.set_stock(b2.id, max(1, int(stock * 0.8)))
            product.set_stock(b3.id, max(1, int(stock * 0.7)))
            db.session.add(product)

    # --- Voucher mẫu ---
    voucher_defs = [
        dict(
            code="SALE10",
            description="Giảm 10% cho đơn hàng",
            discount_type="percent",
            discount_value=10,
            max_discount_amount=20000,
            min_order_amount=100000,
            usage_limit=100,
            expires_at=datetime.utcnow() + timedelta(days=30),
        ),
        dict(
            code="FREESHIP",
            description="Giảm phí vận chuyển toàn quốc",
            discount_type="fixed",
            discount_value=20000,
            max_discount_amount=None,
            min_order_amount=150000,
            usage_limit=None,
            expires_at=datetime.utcnow() + timedelta(days=30),
        ),
        dict(
            code="GIAM20K",
            description="Giảm ngay 20.000đ cho đơn từ 200K",
            discount_type="fixed",
            discount_value=20000,
            max_discount_amount=None,
            min_order_amount=200000,
            usage_limit=200,
            expires_at=datetime.utcnow() + timedelta(days=30),
        ),
        dict(code="WELCOME5", description="Chào thành viên mới: giảm 5% mọi đơn", discount_type="percent",
             discount_value=5, max_discount_amount=15000, min_order_amount=0, usage_limit=None,
             expires_at=datetime.utcnow() + timedelta(days=90)),
        dict(code="BEAUTY15", description="Giảm 15% mỹ phẩm cho đơn từ 300K (tối đa 50K)", discount_type="percent",
             discount_value=15, max_discount_amount=50000, min_order_amount=300000, usage_limit=150,
             expires_at=datetime.utcnow() + timedelta(days=45)),
        dict(code="COMBO50K", description="Giảm 50.000đ cho đơn từ 500K", discount_type="fixed",
             discount_value=50000, max_discount_amount=None, min_order_amount=500000, usage_limit=100,
             expires_at=datetime.utcnow() + timedelta(days=60)),
        dict(code="CUOITUAN", description="Cuối tuần vui vẻ: giảm 12% (tối đa 25K)", discount_type="percent",
             discount_value=12, max_discount_amount=25000, min_order_amount=100000, usage_limit=300,
             expires_at=datetime.utcnow() + timedelta(days=30)),
        dict(code="TET2027", description="Quà Tết: giảm 10.000đ mọi đơn từ 50K", discount_type="fixed",
             discount_value=10000, max_discount_amount=None, min_order_amount=50000, usage_limit=500,
             expires_at=datetime.utcnow() + timedelta(days=120)),
    ]
    for v in voucher_defs:
        if not Voucher.query.filter_by(code=v["code"]).first():
            db.session.add(Voucher(active=True, **v))
    # Voucher riêng từng chi nhánh
    exp = lambda d: datetime.utcnow() + timedelta(days=d)
    branch_vouchers = [
        ("HANOI15", "Giảm 15% riêng cho chi nhánh Hà Nội (tối đa 30K)", "percent", 15, 30000, 80000, None, 45, b1),
        ("HANOI30K", "Chi nhánh Hà Nội giảm 30.000đ cho đơn từ 250K", "fixed", 30000, None, 250000, 100, 30, b1),
        ("HCM15", "Giảm 15% riêng cho chi nhánh TP.HCM (tối đa 30K)", "percent", 15, 30000, 80000, None, 45, b2),
        ("SAIGON25K", "Chi nhánh TP.HCM giảm 25.000đ cho đơn từ 200K", "fixed", 25000, None, 200000, 100, 30, b2),
        ("NAMDINH15", "Giảm 15% riêng cho chi nhánh Nam Định (tối đa 25K)", "percent", 15, 25000, 60000, None, 45, b3),
        ("NAMDINH20K", "Chi nhánh Nam Định giảm 20.000đ cho đơn từ 150K", "fixed", 20000, None, 150000, 100, 30, b3),
    ]
    for code, desc, typ, val, cap, minimum, limit, days, br in branch_vouchers:
        if not Voucher.query.filter_by(code=code).first():
            db.session.add(Voucher(code=code, description=desc, discount_type=typ, discount_value=val,
                                   max_discount_amount=cap, min_order_amount=minimum, usage_limit=limit,
                                   expires_at=exp(days), active=True, branch_id=br.id))
    # THUDUC15 (bản cũ) -> chuyển thành mã TP.HCM nếu CSDL cũ còn
    old = Voucher.query.filter_by(code="THUDUC15").first()
    if old:
        old.description = "Giảm 15% cho chi nhánh TP.HCM (tối đa 30K)"
        old.branch_id = b2.id

    db.session.commit()

    # --- Tài khoản khách demo + vài đánh giá mẫu (để xem giao diện review ngay) ---
    demo = User.query.filter_by(email="khach@demo.vn").first()
    if not demo:
        demo = User(full_name="Khách Demo", email="khach@demo.vn", phone="0912345678")
        demo.set_password("demo123")
        db.session.add(demo)
        db.session.flush()
        print("Đã tạo tài khoản khách demo: khach@demo.vn / demo123")

    sample_reviews = [(slugify(n), r, c) for n, r, c in SAMPLE_REVIEWS]
    for slug, rating, comment in sample_reviews:
        product = Product.query.filter_by(slug=slug).first()
        if product and not Review.query.filter_by(product_id=product.id, user_id=demo.id).first():
            db.session.add(Review(product_id=product.id, user_id=demo.id, rating=rating, comment=comment))

    db.session.commit()

    # --- Phiếu nhập + đơn hàng mẫu (để xem báo cáo, hiệu suất nhân viên, hạn dùng) ---
    manager = User.query.filter_by(email="quanly@beautyshop.vn").first()
    staff = User.query.filter_by(email="nhanvien@beautyshop.vn").first()
    if manager and staff and PhieuNhap.query.count() == 0:
        sup = Supplier.query.filter_by(name=SUPPLIER_DEFS[0]["name"]).first()
        r1 = PhieuNhap(code="PN" + datetime.utcnow().strftime("%Y%m%d") + "001", supplier_id=sup.id,
                       created_by_id=manager.id, assigned_to_id=staff.id, branch_id=b1.id, note="Nhập serum và kem dưỡng đợt 1")
        for pname, qty, price, days in SAMPLE_RECEIPT_PENDING:
            p = Product.query.filter_by(slug=slugify(pname)).first()
            if p:
                r1.items.append(ChiTietPhieuNhap(product_id=p.id, quantity=qty, import_price=price,
                                                 expiry_date=(datetime.utcnow() + timedelta(days=days)).date()))
        db.session.add(r1)  # phiếu đang chờ nhân viên ghi nhận

        r2 = PhieuNhap(code="PN" + (datetime.utcnow() - timedelta(days=3)).strftime("%Y%m%d") + "001", supplier_id=sup.id,
                       created_by_id=manager.id, assigned_to_id=staff.id, branch_id=b1.id, status="completed",
                       created_at=datetime.utcnow() - timedelta(days=4),  # lập phiếu trước, nhập kho sau
                       received_by_id=staff.id, received_at=datetime.utcnow() - timedelta(days=3), note="Phiếu mẫu đã nhập kho")
        done_name, done_qty, done_price = SAMPLE_RECEIPT_DONE
        p = Product.query.filter_by(slug=slugify(done_name)).first()
        if p:
            r2.items.append(ChiTietPhieuNhap(product_id=p.id, quantity=done_qty, received_quantity=done_qty, remaining_quantity=done_qty,
                                             import_price=done_price, expiry_date=(datetime.utcnow() + timedelta(days=120)).date()))
            r2.total_amount = done_qty * done_price
        db.session.add(r2)

    if demo and staff and Order.query.count() == 0:
        samples = [(slugify(n), q) for n, q in SAMPLE_ORDERS]
        for i, (slug, qty) in enumerate(samples):
            p = Product.query.filter_by(slug=slug).first()
            if not p:
                continue
            when = datetime.utcnow() - timedelta(days=i * 2)
            o = Order(user_id=demo.id, branch_id=b1.id, code=f"DH{when.strftime('%Y%m%d')}0{i}", receiver_name=demo.full_name,
                      receiver_phone="0912345678", shipping_address="12 Nguyễn Huệ, Quận 1, TP.HCM",
                      payment_method="cod", subtotal_amount=p.final_price * qty, total_amount=p.final_price * qty,
                      status="completed", is_paid=True, handled_by_id=staff.id, handled_at=when,
                      completed_at=when, created_at=when)
            o.items.append(OrderItem(product_id=p.id, product_name=p.name, price=p.final_price, quantity=qty,
                                     cost_price=p.cost_price))
            db.session.add(o)
    db.session.commit()
    print(
        f"Đã tạo xong dữ liệu mẫu! ({len(sample_products)} sản phẩm, {len(category_defs)} danh mục chính, {len(SUBCATEGORY_DEFS)} danh mục con, "
        f"{len(supplier_defs)} nhà cung cấp, {len(voucher_defs)} voucher)"
    )

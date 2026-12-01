"""
Dữ liệu mẫu của BeautyShop (6 danh mục chính, các danh mục con và 207 sản phẩm theo bảng danh mục).
Được dùng bởi seed.py (nạp vào CSDL) và scripts/generate_product_images.py (tạo ảnh minh họa).
Ảnh của mỗi sản phẩm có tên = slug của tên sản phẩm + ".jpg" (xem hàm image_name).
"""
from utils.helpers import slugify

SUPPLIER_DEFS = [
    dict(name="Công ty TNHH Mỹ Phẩm Sài Gòn", contact_name="Nguyễn Văn An", phone="0901234567", email="contact@myphamsaigon.vn",
         address="123 Nguyễn Trãi, Quận 5, TP.HCM", note="Chuyên sản phẩm chăm sóc da mặt: tẩy trang, sữa rửa mặt, serum, kem dưỡng, kem chống nắng"),
    dict(name="Công ty TNHH Trang Điểm Hoa Anh Đào", contact_name="Trần Thị Bích", phone="0912345678", email="sales@hoaanhdao.com.vn",
         address="45 Lý Thường Kiệt, Hoàn Kiếm, Hà Nội", note="Nhà cung cấp kem lót, kem nền, phấn, son, má hồng, mascara và các dòng trang điểm"),
    dict(name="Cơ Sở Dược Mỹ Phẩm Thiên Nhiên Việt", contact_name="Lê Văn Cường", phone="0923456789", email="thiennhienviet@gmail.com",
         address="Xã Tân Lập, Đan Phượng, Hà Nội", note="Dầu gội, dầu xả, kem ủ và tinh dầu dưỡng tóc chiết xuất thảo mộc"),
    dict(name="Đại Lý Nước Hoa Và Body Hương Sắc", contact_name="Phạm Thị Dung", phone="0934567890", email="daily.huongsac@gmail.com",
         address="78 Cách Mạng Tháng 8, Quận 3, TP.HCM", note="Cung cấp nước hoa, xịt thơm body, sữa tắm, sữa dưỡng thể, sản phẩm chăm sóc cơ thể"),
    dict(name="Công ty TNHH Dụng Cụ Làm Đẹp Việt Mỹ", contact_name="Hoàng Minh Tuấn", phone="0945678901", email="sales@dungcuvietmy.vn",
         address="210 Lê Văn Sỹ, Quận Phú Nhuận, TP.HCM", note="Cọ, mút trang điểm, bông tẩy trang, máy rửa mặt và dụng cụ chăm sóc da"),
]

SKIN = SUPPLIER_DEFS[0]["name"]
MAKEUP = SUPPLIER_DEFS[1]["name"]
HAIR = SUPPLIER_DEFS[2]["name"]
BODY = SUPPLIER_DEFS[3]["name"]
TOOLS = SUPPLIER_DEFS[4]["name"]

# Cây danh mục: (danh mục chính, icon, nhà cung cấp, [(danh mục con, [(tên SP, giá gốc, giá sale hoặc None, tồn kho, mô tả), ...]), ...])
CATALOG = [
    ("Chăm sóc da mặt", "🧴", SKIN, [
        ("Kem dưỡng", [
            ("Kem dưỡng ẩm Neutrogena Hydro Boost 50g", 319000, None, 60, "Kem dưỡng ẩm Neutrogena Hydro Boost 50g chính hãng. Kem dưỡng cấp ẩm, nuôi dưỡng và làm mềm mịn da, phù hợp dùng hằng ngày."),
            ("Kem dưỡng da Dove đa năng cho mặt và cơ thể", 400000, None, 50, "Kem dưỡng da Dove đa năng cho mặt và cơ thể chính hãng. Kem dưỡng cấp ẩm, nuôi dưỡng và làm mềm mịn da, phù hợp dùng hằng ngày."),
            ("Kem dưỡng ẩm CeraVe Moisturising Cream", 450000, None, 35, "Kem dưỡng ẩm CeraVe Moisturising Cream chính hãng. Kem dưỡng cấp ẩm, nuôi dưỡng và làm mềm mịn da, phù hợp dùng hằng ngày."),
            ("Kem dưỡng ẩm chống nứt nẻ Johnson's", 64000, None, 45, "Kem dưỡng ẩm chống nứt nẻ Johnson's chính hãng. Kem dưỡng cấp ẩm, nuôi dưỡng và làm mềm mịn da, phù hợp dùng hằng ngày."),
            ("Sáp dưỡng ẩm Vaseline 100ml", 115000, None, 40, "Sáp dưỡng ẩm Vaseline 100ml chính hãng. Kem dưỡng cấp ẩm, nuôi dưỡng và làm mềm mịn da, phù hợp dùng hằng ngày."),
            ("Kem dưỡng ẩm Cocoon dạng thạch làm sáng da", 192000, None, 55, "Kem dưỡng ẩm Cocoon dạng thạch làm sáng da chính hãng. Kem dưỡng cấp ẩm, nuôi dưỡng và làm mềm mịn da, phù hợp dùng hằng ngày."),
            ("Kem dưỡng ẩm Olay Regenerist ban đêm", 269500, None, 48, "Kem dưỡng ẩm Olay Regenerist ban đêm chính hãng. Kem dưỡng cấp ẩm, nuôi dưỡng và làm mềm mịn da, phù hợp dùng hằng ngày."),
            ("Kem dưỡng ẩm Olay Luminous Niacinamide AHA", 324000, None, 38, "Kem dưỡng ẩm Olay Luminous Niacinamide AHA chính hãng. Kem dưỡng cấp ẩm, nuôi dưỡng và làm mềm mịn da, phù hợp dùng hằng ngày."),
        ]),
        ("Sữa rửa mặt", [
            ("Sữa rửa mặt Dove Nhật Bản 130g", 150000, None, 70, "Sữa rửa mặt Dove Nhật Bản 130g chính hãng. Sữa rửa mặt làm sạch bụi bẩn và dầu thừa, giữ da mềm mịn không khô căng."),
            ("Sữa rửa mặt Cocoon Sen Hậu Giang 140ml", 135000, None, 30, "Sữa rửa mặt Cocoon Sen Hậu Giang 140ml chính hãng. Sữa rửa mặt làm sạch bụi bẩn và dầu thừa, giữ da mềm mịn không khô căng."),
            ("Sữa rửa mặt Simple 150ml", 225000, None, 60, "Sữa rửa mặt Simple 150ml chính hãng. Sữa rửa mặt làm sạch bụi bẩn và dầu thừa, giữ da mềm mịn không khô căng."),
            ("Gel rửa mặt Hada Labo Advanced Nourish", 79000, None, 50, "Gel rửa mặt Hada Labo Advanced Nourish chính hãng. Sữa rửa mặt làm sạch bụi bẩn và dầu thừa, giữ da mềm mịn không khô căng."),
            ("Sữa rửa mặt Decumar", 76000, None, 35, "Sữa rửa mặt Decumar chính hãng. Sữa rửa mặt làm sạch bụi bẩn và dầu thừa, giữ da mềm mịn không khô căng."),
            ("Sữa rửa mặt CeraVe Hydrating Cleanser 236ml", 210000, None, 45, "Sữa rửa mặt CeraVe Hydrating Cleanser 236ml chính hãng. Sữa rửa mặt làm sạch bụi bẩn và dầu thừa, giữ da mềm mịn không khô căng."),
        ]),
        ("Toner", [
            ("Nước hoa hồng Skin1004 Centella Toning 210ml", 336000, None, 40, "Nước hoa hồng Skin1004 Centella Toning 210ml chính hãng. Toner cân bằng độ pH, làm dịu và cấp ẩm cho da sau bước làm sạch."),
            ("Toner pad Colorkey Luminous Lotus 210ml", 322000, 244000, 55, "Toner pad Colorkey Luminous Lotus 210ml chính hãng. Toner cân bằng độ pH, làm dịu và cấp ẩm cho da sau bước làm sạch."),
            ("Toner Decumar Advanced cho da mụn", 185000, None, 48, "Toner Decumar Advanced cho da mụn chính hãng. Toner cân bằng độ pH, làm dịu và cấp ẩm cho da sau bước làm sạch."),
            ("Nước hoa hồng Simple Kind To Skin 200ml", 126000, None, 38, "Nước hoa hồng Simple Kind To Skin 200ml chính hãng. Toner cân bằng độ pH, làm dịu và cấp ẩm cho da sau bước làm sạch."),
            ("Nước cân bằng Cocoon bí đao 310ml", 295000, None, 70, "Nước cân bằng Cocoon bí đao 310ml chính hãng. Toner cân bằng độ pH, làm dịu và cấp ẩm cho da sau bước làm sạch."),
        ]),
        ("Serum", [
            ("Serum d'Alba White Truffle dạng xịt 100ml", 305000, None, 30, "Serum d'Alba White Truffle dạng xịt 100ml chính hãng. Serum đặc trị thẩm thấu nhanh, hỗ trợ da sáng, đều màu và khỏe hơn."),
            ("Tinh chất Cocoon bí đao Winter Melon N7 70ml", 295000, None, 60, "Tinh chất Cocoon bí đao Winter Melon N7 70ml chính hãng. Serum đặc trị thẩm thấu nhanh, hỗ trợ da sáng, đều màu và khỏe hơn."),
            ("Tinh chất Torriden Dive-In Serum 50ml", 330000, None, 50, "Tinh chất Torriden Dive-In Serum 50ml chính hãng. Serum đặc trị thẩm thấu nhanh, hỗ trợ da sáng, đều màu và khỏe hơn."),
            ("Serum CeraVe Resurfacing Retinol 30ml", 535000, None, 35, "Serum CeraVe Resurfacing Retinol 30ml chính hãng. Serum đặc trị thẩm thấu nhanh, hỗ trợ da sáng, đều màu và khỏe hơn."),
            ("Tinh chất Prettyskin Hydra B5 Max 50ml", 361000, None, 45, "Tinh chất Prettyskin Hydra B5 Max 50ml chính hãng. Serum đặc trị thẩm thấu nhanh, hỗ trợ da sáng, đều màu và khỏe hơn."),
            ("Tinh chất rau má Skin1004 Centella Ampoule", 408000, 374000, 40, "Tinh chất rau má Skin1004 Centella Ampoule chính hãng. Serum đặc trị thẩm thấu nhanh, hỗ trợ da sáng, đều màu và khỏe hơn."),
        ]),
        ("Kem chống nắng", [
            ("Kem chống nắng L'Oréal UV Defender Bright & Clear 50ml", 294000, None, 55, "Kem chống nắng L'Oréal UV Defender Bright & Clear 50ml chính hãng. Kem chống nắng bảo vệ da khỏi tia UV, kết cấu nhẹ, dễ tán và không bết dính."),
            ("Kem chống nắng Decumar Advanced ngừa mụn", 265000, None, 48, "Kem chống nắng Decumar Advanced ngừa mụn chính hãng. Kem chống nắng bảo vệ da khỏi tia UV, kết cấu nhẹ, dễ tán và không bết dính."),
            ("Kem chống nắng Skin1004 Centella Air-Fit SPF50+", 259000, None, 38, "Kem chống nắng Skin1004 Centella Air-Fit SPF50+ chính hãng. Kem chống nắng bảo vệ da khỏi tia UV, kết cấu nhẹ, dễ tán và không bết dính."),
            ("Kem chống nắng Beplain Sunmuse Tone Up", 260000, 188000, 70, "Kem chống nắng Beplain Sunmuse Tone Up chính hãng. Kem chống nắng bảo vệ da khỏi tia UV, kết cấu nhẹ, dễ tán và không bết dính."),
        ]),
        ("Tẩy trang", [
            ("Nước tẩy trang Garnier Salicylic BHA 400ml", 139000, None, 30, "Nước tẩy trang Garnier Salicylic BHA 400ml chính hãng. Sản phẩm tẩy trang dịu nhẹ, lấy sạch lớp trang điểm và kem chống nắng."),
            ("Nước tẩy trang L'Oréal Micellar Water Refreshing", 186750, None, 60, "Nước tẩy trang L'Oréal Micellar Water Refreshing chính hãng. Sản phẩm tẩy trang dịu nhẹ, lấy sạch lớp trang điểm và kem chống nắng."),
            ("Nước tẩy trang Simple Micellar 200ml", 80000, None, 50, "Nước tẩy trang Simple Micellar 200ml chính hãng. Sản phẩm tẩy trang dịu nhẹ, lấy sạch lớp trang điểm và kem chống nắng."),
            ("Nước tẩy trang Cocoon Sen Hậu Giang 500ml", 309000, None, 35, "Nước tẩy trang Cocoon Sen Hậu Giang 500ml chính hãng. Sản phẩm tẩy trang dịu nhẹ, lấy sạch lớp trang điểm và kem chống nắng."),
            ("Nước tẩy trang Cocoon bí đao 500ml", 295000, None, 45, "Nước tẩy trang Cocoon bí đao 500ml chính hãng. Sản phẩm tẩy trang dịu nhẹ, lấy sạch lớp trang điểm và kem chống nắng."),
        ]),
        ("Mặt nạ", [
            ("Mặt nạ giấy Caryophy Portulaca 3in1", 39000, None, 40, "Mặt nạ giấy Caryophy Portulaca 3in1 chính hãng. Mặt nạ cung cấp dưỡng chất, giúp da tươi sáng và mịn màng chỉ sau một lần dùng."),
            ("Mặt nạ nghệ Hưng Yên Cocoon", 339000, 237300, 55, "Mặt nạ nghệ Hưng Yên Cocoon chính hãng. Mặt nạ cung cấp dưỡng chất, giúp da tươi sáng và mịn màng chỉ sau một lần dùng."),
            ("Mặt nạ Yuejin B5 Repair Control EGF 25ml", 18000, None, 48, "Mặt nạ Yuejin B5 Repair Control EGF 25ml chính hãng. Mặt nạ cung cấp dưỡng chất, giúp da tươi sáng và mịn màng chỉ sau một lần dùng."),
            ("Mặt nạ Colorkey Luminous Purifying 25ml", 10000, None, 38, "Mặt nạ Colorkey Luminous Purifying 25ml chính hãng. Mặt nạ cung cấp dưỡng chất, giúp da tươi sáng và mịn màng chỉ sau một lần dùng."),
            ("Mặt nạ Colorkey Luminous Purifying (hộp 10 miếng)", 120000, None, 70, "Mặt nạ Colorkey Luminous Purifying (hộp 10 miếng) chính hãng. Mặt nạ cung cấp dưỡng chất, giúp da tươi sáng và mịn màng chỉ sau một lần dùng."),
        ]),
        ("Tẩy tế bào chết", [
            ("Gel tẩy tế bào chết Rosette 120g", 104000, None, 30, "Gel tẩy tế bào chết Rosette 120g chính hãng. Sản phẩm tẩy tế bào chết giúp loại bỏ lớp da xỉn màu, làm da mịn và sáng hơn."),
            ("Tẩy tế bào chết Caryophy Smart Peeling Gel 250ml", 243000, None, 60, "Tẩy tế bào chết Caryophy Smart Peeling Gel 250ml chính hãng. Sản phẩm tẩy tế bào chết giúp loại bỏ lớp da xỉn màu, làm da mịn và sáng hơn."),
            ("Tẩy tế bào chết Dove 280g", 196000, 147000, 50, "Tẩy tế bào chết Dove 280g chính hãng. Sản phẩm tẩy tế bào chết giúp loại bỏ lớp da xỉn màu, làm da mịn và sáng hơn."),
            ("Tẩy da chết mặt cà phê Đắk Lắk Cocoon 150ml", 105000, None, 35, "Tẩy da chết mặt cà phê Đắk Lắk Cocoon 150ml chính hãng. Sản phẩm tẩy tế bào chết giúp loại bỏ lớp da xỉn màu, làm da mịn và sáng hơn."),
        ]),
        ("Xịt khoáng", [
            ("Xịt khoáng lô hội Aspasia Moist Up 150ml", 75000, None, 45, "Xịt khoáng lô hội Aspasia Moist Up 150ml chính hãng. Xịt khoáng cấp nước tức thì, làm dịu và giữ ẩm cho da suốt ngày dài."),
            ("Xịt khoáng nghệ Hưng Yên Cocoon 130ml", 191500, None, 40, "Xịt khoáng nghệ Hưng Yên Cocoon 130ml chính hãng. Xịt khoáng cấp nước tức thì, làm dịu và giữ ẩm cho da suốt ngày dài."),
        ]),
        ("Kem mắt", [
            ("Kem mắt CNP Laboratory Propolis Essential 50ml", 605000, None, 55, "Kem mắt CNP Laboratory Propolis Essential 50ml chính hãng. Kem dưỡng vùng da mắt giúp giảm quầng thâm, bọng mắt và làm mờ nếp nhăn nhỏ."),
            ("Kem dưỡng mắt Estée Lauder Advanced Night Repair", 699000, None, 48, "Kem dưỡng mắt Estée Lauder Advanced Night Repair chính hãng. Kem dưỡng vùng da mắt giúp giảm quầng thâm, bọng mắt và làm mờ nếp nhăn nhỏ."),
            ("Kem mắt Lancôme Advanced Génifique Yeux 15ml", 1520000, None, 38, "Kem mắt Lancôme Advanced Génifique Yeux 15ml chính hãng. Kem dưỡng vùng da mắt giúp giảm quầng thâm, bọng mắt và làm mờ nếp nhăn nhỏ."),
            ("Kem dưỡng mắt AHC Age Defense Real Eye Cream", 116000, None, 70, "Kem dưỡng mắt AHC Age Defense Real Eye Cream chính hãng. Kem dưỡng vùng da mắt giúp giảm quầng thâm, bọng mắt và làm mờ nếp nhăn nhỏ."),
        ]),
    ]),
    ("Trang điểm", "💄", MAKEUP, [
        ("Kem nền / Cushion", [
            ("Kem nền 3CE Stylenanda Cover Cream Foundation", 550000, None, 30, "Kem nền 3CE Stylenanda Cover Cream Foundation chính hãng. Kem nền cho lớp nền mịn lì tự nhiên, che phủ tốt và bền màu cả ngày."),
            ("Kem nền Mistine Cover All Foundation 30g", 182000, None, 60, "Kem nền Mistine Cover All Foundation 30g chính hãng. Kem nền cho lớp nền mịn lì tự nhiên, che phủ tốt và bền màu cả ngày."),
            ("Kem nền Maybelline Fit Me Matte+ Poreless 30ml", 248000, None, 50, "Kem nền Maybelline Fit Me Matte+ Poreless 30ml chính hãng. Kem nền cho lớp nền mịn lì tự nhiên, che phủ tốt và bền màu cả ngày."),
            ("Phấn nước Lemonade Supermatte Cushion 15g", 295000, 214500, 35, "Phấn nước Lemonade Supermatte Cushion 15g chính hãng. Kem nền cho lớp nền mịn lì tự nhiên, che phủ tốt và bền màu cả ngày."),
            ("Phấn nước Glamrr Q Long Wear DD Cushion SPF50+", 353000, None, 45, "Phấn nước Glamrr Q Long Wear DD Cushion SPF50+ chính hãng. Kem nền cho lớp nền mịn lì tự nhiên, che phủ tốt và bền màu cả ngày."),
            ("Phấn nước 3CE Fitting Mesh Cover Cushion 11g", 619000, None, 40, "Phấn nước 3CE Fitting Mesh Cover Cushion 11g chính hãng. Kem nền cho lớp nền mịn lì tự nhiên, che phủ tốt và bền màu cả ngày."),
            ("Kem nền Uodo Moisturizing Light 30ml", 231000, None, 55, "Kem nền Uodo Moisturizing Light 30ml chính hãng. Kem nền cho lớp nền mịn lì tự nhiên, che phủ tốt và bền màu cả ngày."),
            ("Kem nền Maybelline Super Stay 30H Lumi-Matte 35ml", 358000, None, 48, "Kem nền Maybelline Super Stay 30H Lumi-Matte 35ml chính hãng. Kem nền cho lớp nền mịn lì tự nhiên, che phủ tốt và bền màu cả ngày."),
            ("Kem nền Catrice HD Liquid Coverage 30ml", 259000, None, 38, "Kem nền Catrice HD Liquid Coverage 30ml chính hãng. Kem nền cho lớp nền mịn lì tự nhiên, che phủ tốt và bền màu cả ngày."),
            ("Kem nền Zeesea dạng lỏng kiềm dầu 30ml", 219000, None, 70, "Kem nền Zeesea dạng lỏng kiềm dầu 30ml chính hãng. Kem nền cho lớp nền mịn lì tự nhiên, che phủ tốt và bền màu cả ngày."),
            ("Phấn nước Mistine Cushion Cầu Vồng Xiêm La 13g", 25000, None, 30, "Phấn nước Mistine Cushion Cầu Vồng Xiêm La 13g chính hãng. Kem nền cho lớp nền mịn lì tự nhiên, che phủ tốt và bền màu cả ngày."),
            ("Phấn nước Glamrr Q Vegan Super Glow Cushion 15g", 340000, None, 60, "Phấn nước Glamrr Q Vegan Super Glow Cushion 15g chính hãng. Kem nền cho lớp nền mịn lì tự nhiên, che phủ tốt và bền màu cả ngày."),
        ]),
        ("Phấn phủ", [
            ("Phấn phủ bột Perfect Diary Weightless Soft Velvet 7g", 183000, None, 50, "Phấn phủ bột Perfect Diary Weightless Soft Velvet 7g chính hãng. Phấn phủ mịn nhẹ, kiềm dầu và giữ lớp trang điểm bền màu."),
            ("Phấn phủ nén Zeesea kiềm dầu chống thấm nước 8g", 230000, None, 35, "Phấn phủ nén Zeesea kiềm dầu chống thấm nước 8g chính hãng. Phấn phủ mịn nhẹ, kiềm dầu và giữ lớp trang điểm bền màu."),
            ("Phấn phủ bột 3CE Natural Finish Loose Powder", 389000, None, 45, "Phấn phủ bột 3CE Natural Finish Loose Powder chính hãng. Phấn phủ mịn nhẹ, kiềm dầu và giữ lớp trang điểm bền màu."),
            ("Phấn phủ Carslan Black Magnet Soft Mist 2.0 8g", 364000, None, 40, "Phấn phủ Carslan Black Magnet Soft Mist 2.0 8g chính hãng. Phấn phủ mịn nhẹ, kiềm dầu và giữ lớp trang điểm bền màu."),
            ("Phấn phủ dạng bột Carslan Soft Focus 8g", 259000, None, 55, "Phấn phủ dạng bột Carslan Soft Focus 8g chính hãng. Phấn phủ mịn nhẹ, kiềm dầu và giữ lớp trang điểm bền màu."),
            ("Phấn nén Carslan Black Magnet Soft Focus 3.0 8g", 520000, 338000, 48, "Phấn nén Carslan Black Magnet Soft Focus 3.0 8g chính hãng. Phấn phủ mịn nhẹ, kiềm dầu và giữ lớp trang điểm bền màu."),
        ]),
        ("Phấn mắt", [
            ("Bảng phấn mắt Judydoll 4 màu 4.8g", 213000, None, 38, "Bảng phấn mắt Judydoll 4 màu 4.8g chính hãng. Bảng phấn mắt nhiều tông màu, dễ phối và lên màu chuẩn."),
            ("Bảng phấn mắt Clio Pro Eye Palette Air 12 ô", 500000, None, 70, "Bảng phấn mắt Clio Pro Eye Palette Air 12 ô chính hãng. Bảng phấn mắt nhiều tông màu, dễ phối và lên màu chuẩn."),
            ("Bảng phấn mắt 3CE Mini Multi Eye Color Palette Side By Side", 440000, None, 30, "Bảng phấn mắt 3CE Mini Multi Eye Color Palette Side By Side chính hãng. Bảng phấn mắt nhiều tông màu, dễ phối và lên màu chuẩn."),
            ("Phấn mắt Romand Better Than Eyes 4 ô", 209000, None, 60, "Phấn mắt Romand Better Than Eyes 4 ô chính hãng. Bảng phấn mắt nhiều tông màu, dễ phối và lên màu chuẩn."),
            ("Bảng phấn mắt Gogo Tales Sweet Misty 10 ô", 97800, 68680, 50, "Bảng phấn mắt Gogo Tales Sweet Misty 10 ô chính hãng. Bảng phấn mắt nhiều tông màu, dễ phối và lên màu chuẩn."),
            ("Bảng phấn mắt 3CE Multi Eye Color Palette The Textile 8g", 789000, None, 35, "Bảng phấn mắt 3CE Multi Eye Color Palette The Textile 8g chính hãng. Bảng phấn mắt nhiều tông màu, dễ phối và lên màu chuẩn."),
            ("Phấn mắt Romand Better Than Palette Garden 10 ô", 234500, None, 45, "Phấn mắt Romand Better Than Palette Garden 10 ô chính hãng. Bảng phấn mắt nhiều tông màu, dễ phối và lên màu chuẩn."),
        ]),
        ("Son môi", [
            ("Son thỏi Dior Rouge Forever Forever Nude", 890000, None, 40, "Son thỏi Dior Rouge Forever Forever Nude chính hãng. Son môi lên màu chuẩn, chất son mềm mượt và thoải mái khi thoa."),
            ("Son dưỡng Dior Addict Lip Glow", 899000, None, 55, "Son dưỡng Dior Addict Lip Glow chính hãng. Son môi lên màu chuẩn, chất son mềm mượt và thoải mái khi thoa."),
            ("Son dưỡng Nivea Fruity Shine Strawberry 4.8g", 52000, None, 48, "Son dưỡng Nivea Fruity Shine Strawberry 4.8g chính hãng. Son môi lên màu chuẩn, chất son mềm mượt và thoải mái khi thoa."),
            ("Son dưỡng môi DHC Lip Cream", 149000, None, 38, "Son dưỡng môi DHC Lip Cream chính hãng. Son môi lên màu chuẩn, chất son mềm mượt và thoải mái khi thoa."),
            ("Son dưỡng mỡ hươu Astrid 4.8g", 20000, None, 70, "Son dưỡng mỡ hươu Astrid 4.8g chính hãng. Son môi lên màu chuẩn, chất son mềm mượt và thoải mái khi thoa."),
            ("Son dưỡng dầu dừa Cocoon Coconut Lip Balm 5g", 32000, None, 30, "Son dưỡng dầu dừa Cocoon Coconut Lip Balm 5g chính hãng. Son môi lên màu chuẩn, chất son mềm mượt và thoải mái khi thoa."),
            ("Son kem bùn Into You Airy Lip Mud W5", 159000, None, 60, "Son kem bùn Into You Airy Lip Mud W5 chính hãng. Son môi lên màu chuẩn, chất son mềm mượt và thoải mái khi thoa."),
            ("Son kem bùn Mooekiss Velvet Lip Mud 3g", 126000, None, 50, "Son kem bùn Mooekiss Velvet Lip Mud 3g chính hãng. Son môi lên màu chuẩn, chất son mềm mượt và thoải mái khi thoa."),
            ("Son tint bóng Romand", 299000, None, 35, "Son tint bóng Romand chính hãng. Son môi lên màu chuẩn, chất son mềm mượt và thoải mái khi thoa."),
            ("Son tint Romand Juicy Lasting", 169000, None, 45, "Son tint Romand Juicy Lasting chính hãng. Son môi lên màu chuẩn, chất son mềm mượt và thoải mái khi thoa."),
            ("Son thỏi Merzy Noir In The Lipstick", 199000, None, 40, "Son thỏi Merzy Noir In The Lipstick chính hãng. Son môi lên màu chuẩn, chất son mềm mượt và thoải mái khi thoa."),
            ("Son tint Merzy The Glam Mellow Tint GM5", 199000, None, 55, "Son tint Merzy The Glam Mellow Tint GM5 chính hãng. Son môi lên màu chuẩn, chất son mềm mượt và thoải mái khi thoa."),
            ("Son kem Merzy Dreamy Late Night Mellow Tint 4g", 170000, None, 48, "Son kem Merzy Dreamy Late Night Mellow Tint 4g chính hãng. Son môi lên màu chuẩn, chất son mềm mượt và thoải mái khi thoa."),
            ("Son kem 3CE Blur Water Tint", 359000, None, 38, "Son kem 3CE Blur Water Tint chính hãng. Son môi lên màu chuẩn, chất son mềm mượt và thoải mái khi thoa."),
            ("Son thỏi 3CE Cashmere Hug Lipstick", 299000, None, 70, "Son thỏi 3CE Cashmere Hug Lipstick chính hãng. Son môi lên màu chuẩn, chất son mềm mượt và thoải mái khi thoa."),
            ("Son kem nhung 3CE Velvet Plush #03", 314000, None, 30, "Son kem nhung 3CE Velvet Plush #03 chính hãng. Son môi lên màu chuẩn, chất son mềm mượt và thoải mái khi thoa."),
            ("Son dưỡng YSL Loveshine Candy Glow 3.1g", 999000, None, 60, "Son dưỡng YSL Loveshine Candy Glow 3.1g chính hãng. Son môi lên màu chuẩn, chất son mềm mượt và thoải mái khi thoa."),
        ]),
        ("Mascara / Kẻ mắt", [
            ("Chì kẻ mày 2 đầu không trôi", 55000, None, 50, "Chì kẻ mày 2 đầu không trôi chính hãng. Sản phẩm trang điểm mắt cho đường nét sắc sảo, bền màu và không lem."),
            ("Chì kẻ mắt 3CE Soft Mute Pencil Liner", 223000, None, 35, "Chì kẻ mắt 3CE Soft Mute Pencil Liner chính hãng. Sản phẩm trang điểm mắt cho đường nét sắc sảo, bền màu và không lem."),
            ("Bút kẻ mắt nước siêu mảnh chống thấm nước", 125000, None, 45, "Bút kẻ mắt nước siêu mảnh chống thấm nước chính hãng. Sản phẩm trang điểm mắt cho đường nét sắc sảo, bền màu và không lem."),
            ("Kẻ mắt nước Maybelline Master Precise Allday", 260000, None, 40, "Kẻ mắt nước Maybelline Master Precise Allday chính hãng. Sản phẩm trang điểm mắt cho đường nét sắc sảo, bền màu và không lem."),
            ("Mascara Lemonade Supernatural 7.5g", 159000, None, 55, "Mascara Lemonade Supernatural 7.5g chính hãng. Sản phẩm trang điểm mắt cho đường nét sắc sảo, bền màu và không lem."),
            ("Mascara Browit Nongchat My Everyday 5.5g", 149000, None, 48, "Mascara Browit Nongchat My Everyday 5.5g chính hãng. Sản phẩm trang điểm mắt cho đường nét sắc sảo, bền màu và không lem."),
            ("Mascara Clio Kill Lash Superproof", 249000, None, 38, "Mascara Clio Kill Lash Superproof chính hãng. Sản phẩm trang điểm mắt cho đường nét sắc sảo, bền màu và không lem."),
            ("Mascara Zeesea kháng nước 36h", 139000, None, 70, "Mascara Zeesea kháng nước 36h chính hãng. Sản phẩm trang điểm mắt cho đường nét sắc sảo, bền màu và không lem."),
            ("Mascara Colorkey Volumizing & Curling", 149000, None, 30, "Mascara Colorkey Volumizing & Curling chính hãng. Sản phẩm trang điểm mắt cho đường nét sắc sảo, bền màu và không lem."),
            ("Mascara Kissme màng film dày cong mi", 239000, None, 60, "Mascara Kissme màng film dày cong mi chính hãng. Sản phẩm trang điểm mắt cho đường nét sắc sảo, bền màu và không lem."),
            ("Mascara Maybelline The Hyper Curl Waterproof", 32000, None, 50, "Mascara Maybelline The Hyper Curl Waterproof chính hãng. Sản phẩm trang điểm mắt cho đường nét sắc sảo, bền màu và không lem."),
            ("Mascara Focallure FA169 6g", 69000, None, 35, "Mascara Focallure FA169 6g chính hãng. Sản phẩm trang điểm mắt cho đường nét sắc sảo, bền màu và không lem."),
        ]),
        ("Má hồng", [
            ("Má hồng kem lỏng AZTK 3in1", 109000, None, 45, "Má hồng kem lỏng AZTK 3in1 chính hãng. Sản phẩm má hồng, tạo khối cho gương mặt tươi tắn và có chiều sâu."),
            ("Má hồng kem Peripera Syrupy Tok Cheek 9g", 269000, None, 40, "Má hồng kem Peripera Syrupy Tok Cheek 9g chính hãng. Sản phẩm má hồng, tạo khối cho gương mặt tươi tắn và có chiều sâu."),
            ("Phấn má hồng Peripera Pure Blushed Sunshine", 145000, None, 55, "Phấn má hồng Peripera Pure Blushed Sunshine chính hãng. Sản phẩm má hồng, tạo khối cho gương mặt tươi tắn và có chiều sâu."),
            ("Phấn má hồng Judydoll Pretty Blush 2g", 84000, None, 48, "Phấn má hồng Judydoll Pretty Blush 2g chính hãng. Sản phẩm má hồng, tạo khối cho gương mặt tươi tắn và có chiều sâu."),
            ("Phấn má hồng 3CE Blushlighter", 399000, None, 38, "Phấn má hồng 3CE Blushlighter chính hãng. Sản phẩm má hồng, tạo khối cho gương mặt tươi tắn và có chiều sâu."),
            ("Bảng phấn má hồng Gogo Tales Pink Mist 12 ô", 115000, None, 70, "Bảng phấn má hồng Gogo Tales Pink Mist 12 ô chính hãng. Sản phẩm má hồng, tạo khối cho gương mặt tươi tắn và có chiều sâu."),
        ]),
    ]),
    ("Chăm sóc cơ thể", "🛁", BODY, [
        ("Dưỡng thể", [
            ("Sữa Dưỡng Thể Cetaphil Baby Daily Lotion 400ml", 245000, None, 35, "Sữa Dưỡng Thể Cetaphil Baby Daily Lotion 400ml. Sữa dưỡng thể cấp ẩm, làm mềm và giúp da body mịn màng, sáng khỏe mỗi ngày."),
            ("Sữa Dưỡng Thể Hatomugi The Body Milk 400ml", 129000, None, 40, "Sữa Dưỡng Thể Hatomugi The Body Milk 400ml. Sữa dưỡng thể cấp ẩm, làm mềm và giúp da body mịn màng, sáng khỏe mỗi ngày."),
            ("Precious Skin Sữa Dưỡng Thể Dưỡng Trắng Da Alpha Arbutin Collagen 3 Plus 500ml", 80000, None, 25, "Precious Skin Sữa Dưỡng Thể Dưỡng Trắng Da Alpha Arbutin Collagen 3 Plus 500ml. Sữa dưỡng thể cấp ẩm, làm mềm và giúp da body mịn màng, sáng khỏe mỗi ngày."),
            ("Hazeline Sữa Dưỡng Thể Matcha Lựu Đỏ Sáng Da", 75000, None, 70, "Hazeline Sữa Dưỡng Thể Matcha Lựu Đỏ Sáng Da. Sữa dưỡng thể cấp ẩm, làm mềm và giúp da body mịn màng, sáng khỏe mỗi ngày."),
            ("Nivea Sữa Dưỡng Thể Trắng Mịn", 117000, None, 35, "Nivea Sữa Dưỡng Thể Trắng Mịn. Sữa dưỡng thể cấp ẩm, làm mềm và giúp da body mịn màng, sáng khỏe mỗi ngày."),
            ("Sữa Dưỡng Thể Olay Làm Sáng Da 260g", 269000, None, 30, "Sữa Dưỡng Thể Olay Làm Sáng Da 260g. Sữa dưỡng thể cấp ẩm, làm mềm và giúp da body mịn màng, sáng khỏe mỗi ngày."),
            ("Vaseline Sữa Dưỡng Thể Gluta-Hya Dưỡng Sáng Ẩm Mượt Ban Đêm 300ml", 148000, None, 50, "Vaseline Sữa Dưỡng Thể Gluta-Hya Dưỡng Sáng Ẩm Mượt Ban Đêm 300ml. Sữa dưỡng thể cấp ẩm, làm mềm và giúp da body mịn màng, sáng khỏe mỗi ngày."),
        ]),
        ("Sữa tắm", [
            ("Sữa Tắm Purité Dưỡng Da Mềm Mịn Hương Hoa Hồng 500ml", 131000, None, 30, "Sữa Tắm Purité Dưỡng Da Mềm Mịn Hương Hoa Hồng 500ml. Sữa tắm làm sạch dịu nhẹ, lưu hương thơm lâu và giữ da mềm mịn sau khi tắm."),
            ("Sữa Tắm Lux Botanicals Hoa Hồng Pháp Nồng Nàn 570g", 111000, None, 40, "Sữa Tắm Lux Botanicals Hoa Hồng Pháp Nồng Nàn 570g. Sữa tắm làm sạch dịu nhẹ, lưu hương thơm lâu và giữ da mềm mịn sau khi tắm."),
            ("Sữa Tắm Olay Ultra Moisture Dưỡng Ẩm", 198000, None, 45, "Sữa Tắm Olay Ultra Moisture Dưỡng Ẩm. Sữa tắm làm sạch dịu nhẹ, lưu hương thơm lâu và giữ da mềm mịn sau khi tắm."),
            ("Sữa Tắm Dove Hương Hoa Anh Đào 500g", 119000, None, 25, "Sữa Tắm Dove Hương Hoa Anh Đào 500g. Sữa tắm làm sạch dịu nhẹ, lưu hương thơm lâu và giữ da mềm mịn sau khi tắm."),
            ("Sữa Tắm Hazeline Sáng Mịn Rạng Ngời Matcha Lựu Đỏ 1kg", 105000, None, 50, "Sữa Tắm Hazeline Sáng Mịn Rạng Ngời Matcha Lựu Đỏ 1kg. Sữa tắm làm sạch dịu nhẹ, lưu hương thơm lâu và giữ da mềm mịn sau khi tắm."),
            ("Sữa Tắm Lifebuoy Bảo Vệ Vượt Trội 10 800g", 153000, None, 35, "Sữa Tắm Lifebuoy Bảo Vệ Vượt Trội 10 800g. Sữa tắm làm sạch dịu nhẹ, lưu hương thơm lâu và giữ da mềm mịn sau khi tắm."),
            ("Sữa Tắm Enchanteur Nước Hoa Dưỡng Da Charming 650g", 199000, None, 60, "Sữa Tắm Enchanteur Nước Hoa Dưỡng Da Charming 650g. Sữa tắm làm sạch dịu nhẹ, lưu hương thơm lâu và giữ da mềm mịn sau khi tắm."),
            ("Dove Sữa Tắm Dưỡng Ẩm Chuyên Sâu", 162000, None, 25, "Dove Sữa Tắm Dưỡng Ẩm Chuyên Sâu. Sữa tắm làm sạch dịu nhẹ, lưu hương thơm lâu và giữ da mềm mịn sau khi tắm."),
        ]),
        ("Khử mùi", [
            ("Xịt Khử Mùi Nivea Ngọc Trai Đẹp Quyến Rũ 150ml", 97000, None, 25, "Xịt Khử Mùi Nivea Ngọc Trai Đẹp Quyến Rũ 150ml. Sản phẩm khử mùi giúp khô thoáng, ngăn mùi cơ thể và tự tin suốt cả ngày."),
            ("Enchanteur Lăn Khử Mùi Hương Hoa Diên Vỹ Iris 50ml", 73000, None, 45, "Enchanteur Lăn Khử Mùi Hương Hoa Diên Vỹ Iris 50ml. Sản phẩm khử mùi giúp khô thoáng, ngăn mùi cơ thể và tự tin suốt cả ngày."),
            ("Sáp khử mùi Enchanteur Deluxe Charming 40g", 96900, None, 45, "Sáp khử mùi Enchanteur Deluxe Charming 40g. Sản phẩm khử mùi giúp khô thoáng, ngăn mùi cơ thể và tự tin suốt cả ngày."),
            ("Lăn Khử Mùi Dove 45ml", 72000, None, 60, "Lăn Khử Mùi Dove 45ml. Sản phẩm khử mùi giúp khô thoáng, ngăn mùi cơ thể và tự tin suốt cả ngày."),
            ("Kem Khử Mùi Dove Serum Collagen Sáng Mịn Đều Màu 40ml", 72000, None, 40, "Kem Khử Mùi Dove Serum Collagen Sáng Mịn Đều Màu 40ml. Sản phẩm khử mùi giúp khô thoáng, ngăn mùi cơ thể và tự tin suốt cả ngày."),
        ]),
        ("Vệ sinh cá nhân", [
            ("Dung dịch vệ sinh phụ nữ Lauracy Dịu Nhẹ Cân Bằng pH Dưỡng ẩm sâu 100ml", 230000, None, 35, "Dung dịch vệ sinh phụ nữ Lauracy Dịu Nhẹ Cân Bằng pH Dưỡng ẩm sâu 100ml. Dung dịch vệ sinh dịu nhẹ, cân bằng pH, phù hợp dùng hằng ngày."),
            ("Dung Dịch Vệ Sinh Phụ Nữ Cho Da Nhạy Cảm Femfresh 0% Sensitive Intimate Wash 250ml", 216500, None, 30, "Dung Dịch Vệ Sinh Phụ Nữ Cho Da Nhạy Cảm Femfresh 0% Sensitive Intimate Wash 250ml. Dung dịch vệ sinh dịu nhẹ, cân bằng pH, phù hợp dùng hằng ngày."),
            ("Dung dịch vệ sinh Ziaja Intimate Creamy Wash", 235000, None, 25, "Dung dịch vệ sinh Ziaja Intimate Creamy Wash. Dung dịch vệ sinh dịu nhẹ, cân bằng pH, phù hợp dùng hằng ngày."),
        ]),
        ("Kem dưỡng tay", [
            ("Kem dưỡng tay Nivea Q10, 75ml", 210000, None, 50, "Kem dưỡng tay Nivea Q10, 75ml. Kem dưỡng da tay và móng, cấp ẩm sâu, giúp đôi tay mềm mịn."),
            ("Kem Dưỡng Da Và Móng Tay Vaseline Intensive Care Healthy Hands and Nails 85ml", 69000, None, 50, "Kem Dưỡng Da Và Móng Tay Vaseline Intensive Care Healthy Hands and Nails 85ml. Kem dưỡng da tay và móng, cấp ẩm sâu, giúp đôi tay mềm mịn."),
            ("Kem Dưỡng Da Tay & Móng Vaseline 24h Deep Moisture Hand & Nail Cream 60ml", 35000, None, 45, "Kem Dưỡng Da Tay & Móng Vaseline 24h Deep Moisture Hand & Nail Cream 60ml. Kem dưỡng da tay và móng, cấp ẩm sâu, giúp đôi tay mềm mịn."),
            ("L'Occitane Kem dưỡng da tay Bơ hạt mỡ", 290000, None, 35, "L'Occitane Kem dưỡng da tay Bơ hạt mỡ. Kem dưỡng da tay và móng, cấp ẩm sâu, giúp đôi tay mềm mịn."),
        ]),
        ("Chống nắng body", [
            ("[Hàng Chính Hãng] Kem chống nắng body nâng tone dưỡng trắng da White Conc White CC UV2", 345000, None, 60, "[Hàng Chính Hãng] Kem chống nắng body nâng tone dưỡng trắng da White Conc White CC UV2. Kem chống nắng cho cơ thể, bảo vệ da khỏi tia UV, không bết dính."),
            ("Serum Chống Nắng Biore UV Aqua Rich Body Tone Up 130ml - Peach Pearly", 225000, None, 45, "Serum Chống Nắng Biore UV Aqua Rich Body Tone Up 130ml - Peach Pearly. Kem chống nắng cho cơ thể, bảo vệ da khỏi tia UV, không bết dính."),
            ("Kem chống nắng xịt body trắng da Maycreate 150ml", 89000, None, 35, "Kem chống nắng xịt body trắng da Maycreate 150ml. Kem chống nắng cho cơ thể, bảo vệ da khỏi tia UV, không bết dính."),
            ("Kem Chống Nắng La Roche-Posay Anthelios XL SPF50+ 50ml", 433000, None, 45, "Kem Chống Nắng La Roche-Posay Anthelios XL SPF50+ 50ml. Kem chống nắng cho cơ thể, bảo vệ da khỏi tia UV, không bết dính."),
            ("Kem Chống Nắng Body Shiseido Anessa", 520000, None, 45, "Kem Chống Nắng Body Shiseido Anessa. Kem chống nắng cho cơ thể, bảo vệ da khỏi tia UV, không bết dính."),
            ("Kem Chống Nắng Sunplay Skin Aqua UV Body Cooling Lotion Dưỡng Thể Mát Lạnh 150g", 169000, None, 35, "Kem Chống Nắng Sunplay Skin Aqua UV Body Cooling Lotion Dưỡng Thể Mát Lạnh 150g. Kem chống nắng cho cơ thể, bảo vệ da khỏi tia UV, không bết dính."),
            ("Kem Chống Nắng Thể Thao Banana Boat Sport Ultra SPF80 PA++++", 212000, None, 60, "Kem Chống Nắng Thể Thao Banana Boat Sport Ultra SPF80 PA++++. Kem chống nắng cho cơ thể, bảo vệ da khỏi tia UV, không bết dính."),
        ]),
    ]),
    ("Chăm sóc tóc", "💇", HAIR, [
        ("Dầu gội", [
            ("Bộ Gội Và Xả Olexrs Hair Salon Ngăn Ngừa Rụng Tóc Luxury 500ml", 330000, None, 25, "Bộ Gội Và Xả Olexrs Hair Salon Ngăn Ngừa Rụng Tóc Luxury 500ml. Dầu gội làm sạch da đầu, giảm gãy rụng, cho mái tóc suôn mượt và thơm lâu."),
            ("Dầu Gội L'Oréal Paris Extraordinary Oil Dưỡng Tóc Suôn Mượt Cao Cấp 440ml", 99999, 55000, 50, "Dầu Gội L'Oréal Paris Extraordinary Oil Dưỡng Tóc Suôn Mượt Cao Cấp 440ml. Dầu gội làm sạch da đầu, giảm gãy rụng, cho mái tóc suôn mượt và thơm lâu."),
            ("Dầu Gội Bưởi Cocoon Pomelo Shampoo Giảm Gãy Rụng & Kích Thích Mọc Tóc 310ml", 265000, None, 25, "Dầu Gội Bưởi Cocoon Pomelo Shampoo Giảm Gãy Rụng & Kích Thích Mọc Tóc 310ml. Dầu gội làm sạch da đầu, giảm gãy rụng, cho mái tóc suôn mượt và thơm lâu."),
            ("Dầu Gội TRESemmé Keratin Vào Nếp Suôn Mượt 640g", 182500, None, 60, "Dầu Gội TRESemmé Keratin Vào Nếp Suôn Mượt 640g. Dầu gội làm sạch da đầu, giảm gãy rụng, cho mái tóc suôn mượt và thơm lâu."),
            ("Dầu Gội Olexrs + Hair Salon Argan Oil 500ml", 150000, None, 45, "Dầu Gội Olexrs + Hair Salon Argan Oil 500ml. Dầu gội làm sạch da đầu, giảm gãy rụng, cho mái tóc suôn mượt và thơm lâu."),
            ("Dầu gội Dược liệu Nguyên Xuân Vàng Hoa Linh 275ml giảm gãy rụng tóc khô và xơ", 117000, None, 45, "Dầu gội Dược liệu Nguyên Xuân Vàng Hoa Linh 275ml giảm gãy rụng tóc khô và xơ. Dầu gội làm sạch da đầu, giảm gãy rụng, cho mái tóc suôn mượt và thơm lâu."),
            ("Dầu Gội Clear 48 Giờ Sạch Gàu Ngứa 630g", 169000, None, 60, "Dầu Gội Clear 48 Giờ Sạch Gàu Ngứa 630g. Dầu gội làm sạch da đầu, giảm gãy rụng, cho mái tóc suôn mượt và thơm lâu."),
            ("Dove Dầu Gội Ngăn Gãy Rụng Tóc 325g", 135000, None, 60, "Dove Dầu Gội Ngăn Gãy Rụng Tóc 325g. Dầu gội làm sạch da đầu, giảm gãy rụng, cho mái tóc suôn mượt và thơm lâu."),
            ("Dầu Gội Dove Derma Scalp Giảm Rụng", 143000, None, 35, "Dầu Gội Dove Derma Scalp Giảm Rụng. Dầu gội làm sạch da đầu, giảm gãy rụng, cho mái tóc suôn mượt và thơm lâu."),
            ("Rejoice Dầu Gội Hoa Hồng Jeju Thơm Mềm Mượt", 150000, None, 45, "Rejoice Dầu Gội Hoa Hồng Jeju Thơm Mềm Mượt. Dầu gội làm sạch da đầu, giảm gãy rụng, cho mái tóc suôn mượt và thơm lâu."),
            ("Dầu Gội Xả Palmolive Suôn Mượt Từ Dầu Oliu Và Keratin 600ml", 130000, None, 50, "Dầu Gội Xả Palmolive Suôn Mượt Từ Dầu Oliu Và Keratin 600ml. Dầu gội làm sạch da đầu, giảm gãy rụng, cho mái tóc suôn mượt và thơm lâu."),
            ("Dầu Gội Sunsilk Ngăn Gãy Rụng Tóc 380ml", 113000, None, 60, "Dầu Gội Sunsilk Ngăn Gãy Rụng Tóc 380ml. Dầu gội làm sạch da đầu, giảm gãy rụng, cho mái tóc suôn mượt và thơm lâu."),
        ]),
        ("Dầu xả", [
            ("Dầu Xả Giảm Rụng Tóc L'Oréal Paris Full Resist Detangling Conditioner 440ml", 249000, None, 25, "Dầu Xả Giảm Rụng Tóc L'Oréal Paris Full Resist Detangling Conditioner 440ml. Dầu xả giúp tóc mềm mượt, dễ chải và phục hồi tóc hư tổn."),
            ("Sunsilk Dầu Xả Thiên Nhiên Ngăn Gãy Rụng Tóc 330ml", 115000, None, 45, "Sunsilk Dầu Xả Thiên Nhiên Ngăn Gãy Rụng Tóc 330ml. Dầu xả giúp tóc mềm mượt, dễ chải và phục hồi tóc hư tổn."),
            ("Dầu Xả Olexrs Argan Oil Collagen Complex Repairing Conditioner 960ml", 220000, None, 60, "Dầu Xả Olexrs Argan Oil Collagen Complex Repairing Conditioner 960ml. Dầu xả giúp tóc mềm mượt, dễ chải và phục hồi tóc hư tổn."),
            ("Dầu Xả TRESemmé Salon Rebond Ngăn Hư Tổn Gãy Rụng Chai 620g", 182500, None, 60, "Dầu Xả TRESemmé Salon Rebond Ngăn Hư Tổn Gãy Rụng Chai 620g. Dầu xả giúp tóc mềm mượt, dễ chải và phục hồi tóc hư tổn."),
            ("Dầu Xả Pantene Pro-V Phục Hồi Hư Tổn", 179000, None, 30, "Dầu Xả Pantene Pro-V Phục Hồi Hư Tổn. Dầu xả giúp tóc mềm mượt, dễ chải và phục hồi tóc hư tổn."),
            ("Dầu Xả Pantene Dưỡng Tóc Hư Tổn 150ml", 59000, None, 30, "Dầu Xả Pantene Dưỡng Tóc Hư Tổn 150ml. Dầu xả giúp tóc mềm mượt, dễ chải và phục hồi tóc hư tổn."),
            ("Dầu xả dược liệu Nguyên Xuân chính hãng", 76000, None, 70, "Dầu xả dược liệu Nguyên Xuân chính hãng. Dầu xả giúp tóc mềm mượt, dễ chải và phục hồi tóc hư tổn."),
            ("Dầu Xả Tóc Rejoice 3-Trong-1 Tinh Dầu Argan Siêu Mềm Mượt Chai 630ml/Tuýp 300ml", 96400, None, 50, "Dầu Xả Tóc Rejoice 3-Trong-1 Tinh Dầu Argan Siêu Mềm Mượt Chai 630ml/Tuýp 300ml. Dầu xả giúp tóc mềm mượt, dễ chải và phục hồi tóc hư tổn."),
        ]),
        ("Tinh dầu dưỡng tóc", [
            ("Tinh Dầu Dưỡng Tóc Olexrs 80ml", 119000, None, 30, "Tinh Dầu Dưỡng Tóc Olexrs 80ml. Tinh dầu dưỡng tóc nuôi dưỡng chiều dài tóc, giảm khô xơ và chẻ ngọn."),
        ]),
        ("Xịt dưỡng tóc", [
            ("Xịt dưỡng tóc Pantene Pro-V Conditioning Hair Mist Detangler giúp tóc mềm mượt, giảm hư tổn", 377000, None, 60, "Xịt dưỡng tóc Pantene Pro-V Conditioning Hair Mist Detangler giúp tóc mềm mượt, giảm hư tổn. Xịt/nước dưỡng tóc giúp tóc mềm mượt, giảm rối và bảo vệ tóc hằng ngày."),
            ("Xịt Dưỡng Tóc Dove Amino Bond Repair Bi-phase Serum + Oil", 138000, None, 60, "Xịt Dưỡng Tóc Dove Amino Bond Repair Bi-phase Serum + Oil. Xịt/nước dưỡng tóc giúp tóc mềm mượt, giảm rối và bảo vệ tóc hằng ngày."),
            ("Nước Dưỡng Tóc Tinh Dầu Bưởi Cocoon Pomelo Hair Tonic 140ml", 132000, None, 25, "Nước Dưỡng Tóc Tinh Dầu Bưởi Cocoon Pomelo Hair Tonic 140ml. Xịt/nước dưỡng tóc giúp tóc mềm mượt, giảm rối và bảo vệ tóc hằng ngày."),
            ("Nước Dưỡng Tóc Tinh Dầu Bưởi Cocoon 140ml", 162000, None, 40, "Nước Dưỡng Tóc Tinh Dầu Bưởi Cocoon 140ml. Xịt/nước dưỡng tóc giúp tóc mềm mượt, giảm rối và bảo vệ tóc hằng ngày."),
            ("Nước Dưỡng Tóc Cho Tóc Khô Xơ & Hư Tổn Double Rich 250ml", 84000, None, 40, "Nước Dưỡng Tóc Cho Tóc Khô Xơ & Hư Tổn Double Rich 250ml. Xịt/nước dưỡng tóc giúp tóc mềm mượt, giảm rối và bảo vệ tóc hằng ngày."),
        ]),
        ("Kem ủ tóc", [
            ("Kem Ủ Tóc Olexrs+HairSalon Argan Oil Collagen Complex Repair Mask 500ml", 170000, None, 60, "Kem Ủ Tóc Olexrs+HairSalon Argan Oil Collagen Complex Repair Mask 500ml. Kem ủ tóc phục hồi chuyên sâu, nuôi dưỡng tóc khô xơ hư tổn."),
            ("Kem ủ tóc collagen tươi A86 phục hồi tóc hư tổn khô xơ 500ml", 250000, 235000, 25, "Kem ủ tóc collagen tươi A86 phục hồi tóc hư tổn khô xơ 500ml. Kem ủ tóc phục hồi chuyên sâu, nuôi dưỡng tóc khô xơ hư tổn."),
            ("Dove Kem Ủ Phục Hồi Hư Tổn Hyaluronic Acid + Ceramide 300ml", 164000, None, 30, "Dove Kem Ủ Phục Hồi Hư Tổn Hyaluronic Acid + Ceramide 300ml. Kem ủ tóc phục hồi chuyên sâu, nuôi dưỡng tóc khô xơ hư tổn."),
            ("Kem Ủ Tóc Garnier Fructis Hair Food Phục Hồi Dưỡng Ẩm 390ml", 285000, None, 70, "Kem Ủ Tóc Garnier Fructis Hair Food Phục Hồi Dưỡng Ẩm 390ml. Kem ủ tóc phục hồi chuyên sâu, nuôi dưỡng tóc khô xơ hư tổn."),
            ("Kem Ủ Tóc TRESemmé Salon Rebond Giảm Gãy Rụng 180ml", 169099, None, 40, "Kem Ủ Tóc TRESemmé Salon Rebond Giảm Gãy Rụng 180ml. Kem ủ tóc phục hồi chuyên sâu, nuôi dưỡng tóc khô xơ hư tổn."),
            ("Kem Ủ Tóc Bưởi Cocoon 200ml", 169000, None, 35, "Kem Ủ Tóc Bưởi Cocoon 200ml. Kem ủ tóc phục hồi chuyên sâu, nuôi dưỡng tóc khô xơ hư tổn."),
        ]),
        ("Sản phẩm tạo kiểu", [
            ("Bọt Tạo Kiểu Nook Giữ Nếp Tóc Vừa Secret Restructuring Fixing Mousse 250ml", 370000, None, 25, "Bọt Tạo Kiểu Nook Giữ Nếp Tóc Vừa Secret Restructuring Fixing Mousse 250ml. Sản phẩm tạo kiểu giữ nếp tóc tự nhiên, không bết dính."),
            ("Gel tạo kiểu tóc Double Rich Hair Gel 250ml", 172800, None, 60, "Gel tạo kiểu tóc Double Rich Hair Gel 250ml. Sản phẩm tạo kiểu giữ nếp tóc tự nhiên, không bết dính."),
            ("Mousse Tạo Kiểu Tóc Familiar Giữ Nếp Mạnh 250ml", 124999, None, 50, "Mousse Tạo Kiểu Tóc Familiar Giữ Nếp Mạnh 250ml. Sản phẩm tạo kiểu giữ nếp tóc tự nhiên, không bết dính."),
            ("Mousse Tạo Kiểu Tóc Double Rich Giữ Nếp Mạnh 150ml", 73000, None, 35, "Mousse Tạo Kiểu Tóc Double Rich Giữ Nếp Mạnh 150ml. Sản phẩm tạo kiểu giữ nếp tóc tự nhiên, không bết dính."),
        ]),
    ]),
    ("Nước hoa", "🌸", BODY, [
        ("Nước hoa nữ", [
            ("The Scent Nước hoa Dream 18", 640000, None, 50, "The Scent Nước hoa Dream 18. Nước hoa nữ hương thơm quyến rũ, lưu hương lâu, phù hợp nhiều dịp."),
            ("Nước Hoa Miss Dior Blooming Bouquet EDT", 1030000, None, 50, "Nước Hoa Miss Dior Blooming Bouquet EDT. Nước hoa nữ hương thơm quyến rũ, lưu hương lâu, phù hợp nhiều dịp."),
            ("Nước Hoa Nữ Yves Saint Laurent Black Opium EDP", 398000, None, 40, "Nước Hoa Nữ Yves Saint Laurent Black Opium EDP. Nước hoa nữ hương thơm quyến rũ, lưu hương lâu, phù hợp nhiều dịp."),
            ("Saint Laurent YSL Libre L'eau Nue Nước Hoa de Peau", 1930000, None, 70, "Saint Laurent YSL Libre L'eau Nue Nước Hoa de Peau. Nước hoa nữ hương thơm quyến rũ, lưu hương lâu, phù hợp nhiều dịp."),
            ("Saint Laurent Nước Hoa YSL Libre EDP", 2799000, None, 25, "Saint Laurent Nước Hoa YSL Libre EDP. Nước hoa nữ hương thơm quyến rũ, lưu hương lâu, phù hợp nhiều dịp."),
            ("Nước Hoa Nữ Armaf Club de Nuit EDP 105ml", 749000, None, 30, "Nước Hoa Nữ Armaf Club de Nuit EDP 105ml. Nước hoa nữ hương thơm quyến rũ, lưu hương lâu, phù hợp nhiều dịp."),
            ("Nước Hoa Nữ Chanel Coco Mademoiselle EDP", 2150000, None, 35, "Nước Hoa Nữ Chanel Coco Mademoiselle EDP. Nước hoa nữ hương thơm quyến rũ, lưu hương lâu, phù hợp nhiều dịp."),
            ("Nước Hoa Nữ Chanel Chance EDP 100ml", 2199000, None, 40, "Nước Hoa Nữ Chanel Chance EDP 100ml. Nước hoa nữ hương thơm quyến rũ, lưu hương lâu, phù hợp nhiều dịp."),
        ]),
        ("Nước hoa unisex", [
            ("Nước Hoa Unisex Charme A13 100ml - Hương Thơm Tươi Mát Sang Trọng", 223000, None, 30, "Nước Hoa Unisex Charme A13 100ml - Hương Thơm Tươi Mát Sang Trọng. Nước hoa unisex hương thơm hiện đại, cá tính, phù hợp cả nam và nữ."),
            ("Nước Hoa Unisex Byredo Gypsy Water EDP 100ml", 5450000, None, 25, "Nước Hoa Unisex Byredo Gypsy Water EDP 100ml. Nước hoa unisex hương thơm hiện đại, cá tính, phù hợp cả nam và nữ."),
            ("Nước Hoa NauNau Lavender Thiên Nhiên", 301750, None, 40, "Nước Hoa NauNau Lavender Thiên Nhiên. Nước hoa unisex hương thơm hiện đại, cá tính, phù hợp cả nam và nữ."),
            ("Nước Hoa Le Labo Santal 33", 2000000, None, 60, "Nước Hoa Le Labo Santal 33. Nước hoa unisex hương thơm hiện đại, cá tính, phù hợp cả nam và nữ."),
            ("Jo Malone London Nước Hoa Wood Sage & Sea Salt", 2200000, None, 30, "Jo Malone London Nước Hoa Wood Sage & Sea Salt. Nước hoa unisex hương thơm hiện đại, cá tính, phù hợp cả nam và nữ."),
        ]),
        ("Nước hoa nam", [
            ("Nước hoa Nam BLEU Formen 60ml Lưu hương 8 đến 12 giờ Cosmetic Perfume", 499999, None, 35, "Nước hoa Nam BLEU Formen 60ml Lưu hương 8 đến 12 giờ Cosmetic Perfume. Nước hoa nam hương thơm nam tính, lịch lãm, lưu hương lâu."),
            ("Nước Hoa Nam Charme Basic 60ml", 329000, None, 70, "Nước Hoa Nam Charme Basic 60ml. Nước hoa nam hương thơm nam tính, lịch lãm, lưu hương lâu."),
            ("Nước Hoa Nam Charme Luxury 80ml - Hương Thơm Quyến Rũ, Tự Tin, Sang Trọng", 600600, None, 25, "Nước Hoa Nam Charme Luxury 80ml - Hương Thơm Quyến Rũ, Tự Tin, Sang Trọng. Nước hoa nam hương thơm nam tính, lịch lãm, lưu hương lâu."),
            ("Nước hoa nam sang trọng đẳng cấp Luxury (chính hãng)", 290000, None, 30, "Nước hoa nam sang trọng đẳng cấp Luxury (chính hãng). Nước hoa nam hương thơm nam tính, lịch lãm, lưu hương lâu."),
        ]),
    ]),
    ("Dụng cụ làm đẹp", "🪞", TOOLS, [
        ("Cọ trang điểm", [
            ("Set Cọ Trang Điểm Full Face 14 Cây - trắng kem", 818999, None, 70, "Set Cọ Trang Điểm Full Face 14 Cây - trắng kem. Bộ cọ trang điểm lông mềm, tán đều phấn và kem, hỗ trợ lên lớp makeup mịn."),
            ("11 cọ trang điểm màu hồng, bộ cọ trang điểm, cọ kem nền, cọ phấn mắt", 158000, None, 35, "11 cọ trang điểm màu hồng, bộ cọ trang điểm, cọ kem nền, cọ phấn mắt. Bộ cọ trang điểm lông mềm, tán đều phấn và kem, hỗ trợ lên lớp makeup mịn."),
            ("Bộ Cọ Trang Điểm Mini Mannings Guardian", 99000, None, 45, "Bộ Cọ Trang Điểm Mini Mannings Guardian. Bộ cọ trang điểm lông mềm, tán đều phấn và kem, hỗ trợ lên lớp makeup mịn."),
            ("Bộ cọ trang điểm chiếc bộ dụng cụ cọ trang điểm chuyên nghiệp", 238067, None, 70, "Bộ cọ trang điểm chiếc bộ dụng cụ cọ trang điểm chuyên nghiệp. Bộ cọ trang điểm lông mềm, tán đều phấn và kem, hỗ trợ lên lớp makeup mịn."),
            ("Bộ Cọ Trang Điểm Đa Năng 14 Cây Chuyên Nghiệp Lông Cọ Mềm", 28000, None, 70, "Bộ Cọ Trang Điểm Đa Năng 14 Cây Chuyên Nghiệp Lông Cọ Mềm. Bộ cọ trang điểm lông mềm, tán đều phấn và kem, hỗ trợ lên lớp makeup mịn."),
            ("Bộ dụng cụ làm sạch cọ trang điểm makeup, túi lưới phơi cọ, chậu giặt cọ silicon gấp gọn Gecomo", 40000, None, 30, "Bộ dụng cụ làm sạch cọ trang điểm makeup, túi lưới phơi cọ, chậu giặt cọ silicon gấp gọn Gecomo. Bộ cọ trang điểm lông mềm, tán đều phấn và kem, hỗ trợ lên lớp makeup mịn."),
            ("Bộ dụng cụ làm đẹp lớn, Bộ trang điểm rửa mặt đầy đủ, Một hộp làm đẹp hàng ngày", 177100, None, 50, "Bộ dụng cụ làm đẹp lớn, Bộ trang điểm rửa mặt đầy đủ, Một hộp làm đẹp hàng ngày. Bộ cọ trang điểm lông mềm, tán đều phấn và kem, hỗ trợ lên lớp makeup mịn."),
        ]),
        ("Mút trang điểm", [
            ("Bông Mút Trang Điểm Romand", 49000, None, 30, "Bông Mút Trang Điểm Romand. Mút/bông mút trang điểm mềm mịn, tán nền đều, ít hút sản phẩm."),
            ("Mút Tán Nền Trang Điểm Mastige Kháng Khuẩn Màu Đen", 39000, None, 45, "Mút Tán Nền Trang Điểm Mastige Kháng Khuẩn Màu Đen. Mút/bông mút trang điểm mềm mịn, tán nền đều, ít hút sản phẩm."),
            ("Set 3 Bông Mút Tán Nền Che Khuyết Điểm Amortals TieTie Powder Puff Set", 69000, None, 30, "Set 3 Bông Mút Tán Nền Che Khuyết Điểm Amortals TieTie Powder Puff Set. Mút/bông mút trang điểm mềm mịn, tán nền đều, ít hút sản phẩm."),
            ("Bông mút trang điểm mút mềm mại Maange, dụng cụ đa năng dùng cho phấn phủ dạng bột 51144", 31000, None, 25, "Bông mút trang điểm mút mềm mại Maange, dụng cụ đa năng dùng cho phấn phủ dạng bột 51144. Mút/bông mút trang điểm mềm mịn, tán nền đều, ít hút sản phẩm."),
            ("Mút Trang Điểm Muji", 127000, None, 35, "Mút Trang Điểm Muji. Mút/bông mút trang điểm mềm mịn, tán nền đều, ít hút sản phẩm."),
            ("Bông Mút Trang Điểm Đen Cao Cấp Amortals Hạn Chế Hút Nền", 109000, None, 50, "Bông Mút Trang Điểm Đen Cao Cấp Amortals Hạn Chế Hút Nền. Mút/bông mút trang điểm mềm mịn, tán nền đều, ít hút sản phẩm."),
            ("Mút Trang Điểm Suri Hình Giọt Nước Xéo", 39000, None, 30, "Mút Trang Điểm Suri Hình Giọt Nước Xéo. Mút/bông mút trang điểm mềm mịn, tán nền đều, ít hút sản phẩm."),
        ]),
        ("Dụng cụ mắt & mày", [
            ("Bộ 3 Dụng Cụ Tỉa Lông Mày Gồm Kéo Lược Tiện Dụng Cho Người Mới Bắt Đầu", 18500, None, 50, "Bộ 3 Dụng Cụ Tỉa Lông Mày Gồm Kéo Lược Tiện Dụng Cho Người Mới Bắt Đầu. Dụng cụ hỗ trợ chăm sóc mi và chân mày, dễ dùng cho người mới bắt đầu."),
            ("Bộ Dụng Cụ Cắt Tỉa Lông Mày Toola Multi-function Eyebrow Trimmer Tool Set", 34000, 20000, 30, "Bộ Dụng Cụ Cắt Tỉa Lông Mày Toola Multi-function Eyebrow Trimmer Tool Set. Dụng cụ hỗ trợ chăm sóc mi và chân mày, dễ dùng cho người mới bắt đầu."),
            ("Bấm mi KAI hồng nhựa KQ-0152", 95000, None, 35, "Bấm mi KAI hồng nhựa KQ-0152. Dụng cụ hỗ trợ chăm sóc mi và chân mày, dễ dùng cho người mới bắt đầu."),
            ("Bấm Mi Vacosi Pro Classic Màu Vàng Tím BM08", 99000, None, 60, "Bấm Mi Vacosi Pro Classic Màu Vàng Tím BM08. Dụng cụ hỗ trợ chăm sóc mi và chân mày, dễ dùng cho người mới bắt đầu."),
            ("Dụng cụ mỹ phẩm Máy uốn mi cầm tay màu đen", 79200, None, 45, "Dụng cụ mỹ phẩm Máy uốn mi cầm tay màu đen. Dụng cụ hỗ trợ chăm sóc mi và chân mày, dễ dùng cho người mới bắt đầu."),
            ("Dụng Cụ Hỗ Trợ Kẻ Mắt/Lông Mi 3 Trong 1 Bằng Silicone Tiện Dụng", 60500, None, 35, "Dụng Cụ Hỗ Trợ Kẻ Mắt/Lông Mi 3 Trong 1 Bằng Silicone Tiện Dụng. Dụng cụ hỗ trợ chăm sóc mi và chân mày, dễ dùng cho người mới bắt đầu."),
        ]),
        ("Gương & túi đựng", [
            ("Gương trang điểm mini có khung và chân đứng bằng inox không gỉ HV Store 054", 64000, None, 25, "Gương trang điểm mini có khung và chân đứng bằng inox không gỉ HV Store 054. Gương và túi đựng mỹ phẩm gọn nhẹ, tiện mang theo hằng ngày và khi đi du lịch."),
            ("Gương trang điểm mini Hàn Quốc tiện lợi viền kim loại", 10000, None, 30, "Gương trang điểm mini Hàn Quốc tiện lợi viền kim loại. Gương và túi đựng mỹ phẩm gọn nhẹ, tiện mang theo hằng ngày và khi đi du lịch."),
            ("Gương trang điểm mini để bàn hình đám mây, gương trang điểm di động", 76000, None, 40, "Gương trang điểm mini để bàn hình đám mây, gương trang điểm di động. Gương và túi đựng mỹ phẩm gọn nhẹ, tiện mang theo hằng ngày và khi đi du lịch."),
            ("Túi Đựng Đồ Trang Điểm Makeup Mỹ Phẩm Nhiều Ngăn", 118000, None, 50, "Túi Đựng Đồ Trang Điểm Makeup Mỹ Phẩm Nhiều Ngăn. Gương và túi đựng mỹ phẩm gọn nhẹ, tiện mang theo hằng ngày và khi đi du lịch."),
            ("Set 3 Túi Đựng Mỹ Phẩm, Đồ Trang Điểm, Đồ Cá Nhân Trong Suốt Chống Thấm Nước", 90000, None, 30, "Set 3 Túi Đựng Mỹ Phẩm, Đồ Trang Điểm, Đồ Cá Nhân Trong Suốt Chống Thấm Nước. Gương và túi đựng mỹ phẩm gọn nhẹ, tiện mang theo hằng ngày và khi đi du lịch."),
            ("[Size lớn] Túi đựng đồ trang điểm cỡ lớn, chất liệu da PU chống thấm nước, phom dáng cứng cáp", 160000, None, 40, "[Size lớn] Túi đựng đồ trang điểm cỡ lớn, chất liệu da PU chống thấm nước, phom dáng cứng cáp. Gương và túi đựng mỹ phẩm gọn nhẹ, tiện mang theo hằng ngày và khi đi du lịch."),
            ("Túi đựng đồ trang điểm chất nhung mịn đẹp sang chảnh", 80000, None, 45, "Túi đựng đồ trang điểm chất nhung mịn đẹp sang chảnh. Gương và túi đựng mỹ phẩm gọn nhẹ, tiện mang theo hằng ngày và khi đi du lịch."),
            ("Túi đựng mỹ phẩm trang điểm du lịch, chất liệu da PU, chống thấm nước, có nắp, kéo khóa, S/M/L", 45000, None, 70, "Túi đựng mỹ phẩm trang điểm du lịch, chất liệu da PU, chống thấm nước, có nắp, kéo khóa, S/M/L. Gương và túi đựng mỹ phẩm gọn nhẹ, tiện mang theo hằng ngày và khi đi du lịch."),
            ("Túi đựng cọ trang điểm dọc mang theo ống đựng cọ trang điểm chống bụi cao cấp", 143640, None, 30, "Túi đựng cọ trang điểm dọc mang theo ống đựng cọ trang điểm chống bụi cao cấp. Gương và túi đựng mỹ phẩm gọn nhẹ, tiện mang theo hằng ngày và khi đi du lịch."),
            ("Gương Trang Điểm Đèn LED Để Bàn Gương Cảm Ứng 3 Chế Độ Sáng Xoay 360 Độ Sạc TYPE-C Bismart", 69000, None, 35, "Gương Trang Điểm Đèn LED Để Bàn Gương Cảm Ứng 3 Chế Độ Sáng Xoay 360 Độ Sạc TYPE-C Bismart. Gương và túi đựng mỹ phẩm gọn nhẹ, tiện mang theo hằng ngày và khi đi du lịch."),
        ]),
        ("Máy rửa mặt", [
            ("Máy rửa mặt Magic B-40", 300000, None, 25, "Máy rửa mặt Magic B-40. Máy rửa mặt làm sạch sâu lỗ chân lông, massage nhẹ nhàng cho da mặt."),
            ("Máy rửa mặt silicon rung làm sạch da mặt H2C GentleSilk", 320000, None, 45, "Máy rửa mặt silicon rung làm sạch da mặt H2C GentleSilk. Máy rửa mặt làm sạch sâu lỗ chân lông, massage nhẹ nhàng cho da mặt."),
            ("Máy Rửa Mặt Massage Tích Hợp Liệu Pháp Ánh Sáng và Nhiệt Halio Multi-task Cleansing & Massaging", 899000, None, 30, "Máy Rửa Mặt Massage Tích Hợp Liệu Pháp Ánh Sáng và Nhiệt Halio Multi-task Cleansing & Massaging. Máy rửa mặt làm sạch sâu lỗ chân lông, massage nhẹ nhàng cho da mặt."),
            ("Máy Rửa Mặt Chế Độ Sóng Siêu Âm Massage Cao Cấp Làm Sạch Sâu Da Mặt Giảm Tác Nhân Gây Mụn Sạc USB", 86000, None, 70, "Máy Rửa Mặt Chế Độ Sóng Siêu Âm Massage Cao Cấp Làm Sạch Sâu Da Mặt Giảm Tác Nhân Gây Mụn Sạc USB. Máy rửa mặt làm sạch sâu lỗ chân lông, massage nhẹ nhàng cho da mặt."),
            ("Máy rửa mặt Life360 LE-MRM22 - Đỏ", 390000, None, 40, "Máy rửa mặt Life360 LE-MRM22 - Đỏ. Máy rửa mặt làm sạch sâu lỗ chân lông, massage nhẹ nhàng cho da mặt."),
            ("Máy Rửa Mặt Halio Facial Cleansing & Massaging Device", 319000, None, 60, "Máy Rửa Mặt Halio Facial Cleansing & Massaging Device. Máy rửa mặt làm sạch sâu lỗ chân lông, massage nhẹ nhàng cho da mặt."),
        ]),
        ("Phụ kiện tóc", [
            ("IQAngel 2025 Phụ Kiện Kẹp Tóc Cá Mập Lớn Mới Cho Mái Tóc Dài", 19400, None, 50, "IQAngel 2025 Phụ Kiện Kẹp Tóc Cá Mập Lớn Mới Cho Mái Tóc Dài. Phụ kiện tóc xinh xắn, tiện lợi để tạo kiểu mỗi ngày."),
            ("Bộ 5 Món Dây Buộc Tóc Phụ Kiện Tóc Nơ Đơn Giản Dây Buộc Tóc Mori Phong Cách Dễ Thương", 32400, None, 30, "Bộ 5 Món Dây Buộc Tóc Phụ Kiện Tóc Nơ Đơn Giản Dây Buộc Tóc Mori Phong Cách Dễ Thương. Phụ kiện tóc xinh xắn, tiện lợi để tạo kiểu mỗi ngày."),
            ("Cài Tóc/ Phụ Kiện Tóc Pearls In Velvet thesol.accessories", 99000, None, 35, "Cài Tóc/ Phụ Kiện Tóc Pearls In Velvet thesol.accessories. Phụ kiện tóc xinh xắn, tiện lợi để tạo kiểu mỗi ngày."),
            ("Kẹp tóc vô hình cổ định tóc gãy sau gáy/trán kẹp tóc giúp phụ nữ sắp xếp tóc", 17640, None, 25, "Kẹp tóc vô hình cổ định tóc gãy sau gáy/trán kẹp tóc giúp phụ nữ sắp xếp tóc. Phụ kiện tóc xinh xắn, tiện lợi để tạo kiểu mỗi ngày."),
            ("SET 35 SET Phụ Kiện Tóc Nhiều Món, Set Buộc Tóc, kẹp Tóc", 59000, None, 40, "SET 35 SET Phụ Kiện Tóc Nhiều Món, Set Buộc Tóc, kẹp Tóc. Phụ kiện tóc xinh xắn, tiện lợi để tạo kiểu mỗi ngày."),
            ("Bộ phụ kiện pha hóa chất làm tóc 4 món - đầy đủ dụng cụ", 35900, None, 60, "Bộ phụ kiện pha hóa chất làm tóc 4 món - đầy đủ dụng cụ. Phụ kiện tóc xinh xắn, tiện lợi để tạo kiểu mỗi ngày."),
            ("Phụ kiện tóc nữ bộ dụng cụ tạo kiểu tóc, dụng cụ rút tóc, búi tóc tròn, dụng cụ tết tóc", 25000, None, 25, "Phụ kiện tóc nữ bộ dụng cụ tạo kiểu tóc, dụng cụ rút tóc, búi tóc tròn, dụng cụ tết tóc. Phụ kiện tóc xinh xắn, tiện lợi để tạo kiểu mỗi ngày."),
        ]),
        ("Dụng cụ tẩy lông & móng", [
            ("Bộ Dụng Cụ Cắt Móng Tay 19 Món Thép Không Gỉ Cao Cấp Size Vừa", 96164, None, 40, "Bộ Dụng Cụ Cắt Móng Tay 19 Món Thép Không Gỉ Cao Cấp Size Vừa. Dụng cụ chăm sóc móng bằng thép không gỉ, sắc bén và bền bỉ."),
            ("Dụng cụ cắt móng tay cho bé (KU3019)", 75000, None, 40, "Dụng cụ cắt móng tay cho bé (KU3019). Dụng cụ chăm sóc móng bằng thép không gỉ, sắc bén và bền bỉ."),
            ("Kềm móng Thép M-401 Bao Similli Kềm Nghĩa", 95000, None, 70, "Kềm móng Thép M-401 Bao Similli Kềm Nghĩa. Dụng cụ chăm sóc móng bằng thép không gỉ, sắc bén và bền bỉ."),
            ("Kềm cắt móng Kềm Nghĩa M-01 chính hãng công ty", 275000, None, 60, "Kềm cắt móng Kềm Nghĩa M-01 chính hãng công ty. Dụng cụ chăm sóc móng bằng thép không gỉ, sắc bén và bền bỉ."),
            ("Bộ Dụng Cụ Cắt Móng Tay 19 Món", 60000, None, 25, "Bộ Dụng Cụ Cắt Móng Tay 19 Món. Dụng cụ chăm sóc móng bằng thép không gỉ, sắc bén và bền bỉ."),
            ("Bộ Dụng Cụ Bấm Móng, Cắt Tỉa Móng, Làm Đẹp 18 Chi Tiết Cao Cấp Thép Không Gỉ", 84000, None, 60, "Bộ Dụng Cụ Bấm Móng, Cắt Tỉa Móng, Làm Đẹp 18 Chi Tiết Cao Cấp Thép Không Gỉ. Dụng cụ chăm sóc móng bằng thép không gỉ, sắc bén và bền bỉ."),
        ]),
        ("Dụng cụ chăm sóc da", [
            ("Cây Lăn Massage 2 Bi 3D Cầm Tay Cho Mặt Cổ Vai Và Body", 50000, None, 70, "Cây Lăn Massage 2 Bi 3D Cầm Tay Cho Mặt Cổ Vai Và Body. Dụng cụ massage, chăm sóc da mặt và cơ thể giúp thư giãn, nâng cơ."),
            ("Con Lăn Massage Mặt Đá Lạnh Chăm Sóc Da Làm Dịu Da", 55000, None, 45, "Con Lăn Massage Mặt Đá Lạnh Chăm Sóc Da Làm Dịu Da. Dụng cụ massage, chăm sóc da mặt và cơ thể giúp thư giãn, nâng cơ."),
            ("Cây Lăn Mát Xa Mặt Một Đầu Chăm Sóc Da", 66440, None, 40, "Cây Lăn Mát Xa Mặt Một Đầu Chăm Sóc Da. Dụng cụ massage, chăm sóc da mặt và cơ thể giúp thư giãn, nâng cơ."),
            ("Phụ kiện làm đẹp bóng đôi bằng gỗ 1 cái, dụng cụ chăm sóc da di động mịn màng", 458107, None, 40, "Phụ kiện làm đẹp bóng đôi bằng gỗ 1 cái, dụng cụ chăm sóc da di động mịn màng. Dụng cụ massage, chăm sóc da mặt và cơ thể giúp thư giãn, nâng cơ."),
            ("Máy mát xa mắt điện DECINIE Chống nhăn Lão hóa Chăm sóc mắt Dụng cụ làm đẹp Massage Thiết bị giảm mỏi", 359249, None, 30, "Máy mát xa mắt điện DECINIE Chống nhăn Lão hóa Chăm sóc mắt Dụng cụ làm đẹp Massage Thiết bị giảm mỏi. Dụng cụ massage, chăm sóc da mặt và cơ thể giúp thư giãn, nâng cơ."),
            ("Bông Tắm Hotosu Mềm Mịn Cao Cấp", 27000, None, 45, "Bông Tắm Hotosu Mềm Mịn Cao Cấp. Dụng cụ massage, chăm sóc da mặt và cơ thể giúp thư giãn, nâng cơ."),
        ]),
        ("Bông tẩy trang", [
            ("Bông tẩy trang Vanila 150+40 miếng", 45000, None, 30, "Bông tẩy trang Vanila 150+40 miếng. Bông tẩy trang mềm mại, thấm hút tốt, không xơ bông, dịu nhẹ với da."),
            ("Bông Tẩy Trang Toola Dạng Vuông 50 miếng", 30000, None, 35, "Bông Tẩy Trang Toola Dạng Vuông 50 miếng. Bông tẩy trang mềm mại, thấm hút tốt, không xơ bông, dịu nhẹ với da."),
            ("Bông Tẩy Trang Calla 150 miếng", 50000, None, 35, "Bông Tẩy Trang Calla 150 miếng. Bông tẩy trang mềm mại, thấm hút tốt, không xơ bông, dịu nhẹ với da."),
            ("Bông Tẩy Trang Hotosu Hộp 80 Miếng", 28000, None, 50, "Bông Tẩy Trang Hotosu Hộp 80 Miếng. Bông tẩy trang mềm mại, thấm hút tốt, không xơ bông, dịu nhẹ với da."),
            ("Bông tẩy trang Miniso 180 miếng", 60000, None, 25, "Bông tẩy trang Miniso 180 miếng. Bông tẩy trang mềm mại, thấm hút tốt, không xơ bông, dịu nhẹ với da."),
            ("Cỏ Mềm Bông Tẩy Trang Làm Sạch Da Hộp 50 Miếng", 80000, None, 25, "Cỏ Mềm Bông Tẩy Trang Làm Sạch Da Hộp 50 Miếng. Bông tẩy trang mềm mại, thấm hút tốt, không xơ bông, dịu nhẹ với da."),
            ("Bông Tẩy Trang 52Pure Rii 240 Miếng", 115000, None, 70, "Bông Tẩy Trang 52Pure Rii 240 Miếng. Bông tẩy trang mềm mại, thấm hút tốt, không xơ bông, dịu nhẹ với da."),
            ("Bông Tẩy Trang Silcot 82 Miếng", 38000, None, 35, "Bông Tẩy Trang Silcot 82 Miếng. Bông tẩy trang mềm mại, thấm hút tốt, không xơ bông, dịu nhẹ với da."),
        ]),
    ]),
]

# (tên danh mục chính, icon)
CATEGORY_DEFS = [(parent, icon) for parent, icon, _sup, _subs in CATALOG]
# (tên danh mục con, tên danh mục chính)
SUBCATEGORY_DEFS = [(sub, parent) for parent, _icon, _sup, subs in CATALOG for sub, _items in subs]
# tên danh mục con -> tên danh mục chính
PARENT_OF = dict(SUBCATEGORY_DEFS)

# (tên, danh mục con, giá gốc, giá sale hoặc None, tồn kho, mô tả, nhà cung cấp)
SAMPLE_PRODUCTS = [
    (name, sub, price, sale, stock, desc, supplier)
    for _parent, _icon, supplier, subs in CATALOG
    for sub, items in subs
    for name, price, sale, stock, desc in items
]

# Một vài sản phẩm dùng cho đánh giá / đơn / phiếu nhập mẫu trong seed.py
SAMPLE_REVIEWS = [
    ("Serum CeraVe Resurfacing Retinol 30ml", 5, "Dùng 2 tuần thấy da sáng hơn rõ rệt, thấm nhanh không bết, giao hàng nhanh!"),
    ("Sữa rửa mặt Simple 150ml", 4, "Rửa sạch, da không bị khô, nhưng mùi hơi nồng so với mình."),
    ("Son tint Romand Juicy Lasting", 5, "Màu lên chuẩn, lì mà không khô môi, sẽ mua lại."),
]
SAMPLE_ORDERS = [("Sữa rửa mặt Simple 150ml", 2), ("Kem chống nắng Skin1004 Centella Air-Fit SPF50+", 3), ("Mascara Clio Kill Lash Superproof", 4)]
SAMPLE_RECEIPT_PENDING = [("Tinh chất Torriden Dive-In Serum 50ml", 30, 230000, 540), ("Kem dưỡng ẩm CeraVe Moisturising Cream", 12, 320000, 720)]
SAMPLE_RECEIPT_DONE = ("Nước hoa hồng Simple Kind To Skin 200ml", 20, 90000)


def image_name(product_name):
    # Ảnh sản phẩm nằm ở static/images/products/<slug>.jpg
    return slugify(product_name) + ".jpg"

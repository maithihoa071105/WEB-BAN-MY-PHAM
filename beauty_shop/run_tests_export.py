"""Chạy toàn bộ test bằng pytest rồi xuất danh sách test case + kết quả ra file CSV (mở được bằng Excel).

Cách dùng (đứng ở thư mục beauty_shop):
    python run_tests_export.py                      # chạy tất cả test
    python run_tests_export.py tests/test_roles.py  # chạy riêng một file
Kết quả: ket_qua_test.csv  (và ket_qua_test.xml là báo cáo gốc của pytest)
"""
import csv
import subprocess
import sys
import xml.etree.ElementTree as ET

XML = "ket_qua_test.xml"
CSV = "ket_qua_test.csv"


def main():
    targets = sys.argv[1:] or ["tests"]
    proc = subprocess.run([sys.executable, "-m", "pytest", *targets, "-v", "-p", "no:cacheprovider",
                           f"--junitxml={XML}"])

    root = ET.parse(XML).getroot()
    rows = []
    for tc in root.iter("testcase"):
        module = tc.get("classname", "").split(".")[-1] if tc.get("classname") else ""
        name = tc.get("name", "")
        func, _, param = name.partition("[")
        param = param[:-1] if param.endswith("]") else ""
        if tc.find("failure") is not None:
            status, msg = "FAILED", (tc.find("failure").get("message") or "")
        elif tc.find("error") is not None:
            status, msg = "ERROR", (tc.find("error").get("message") or "")
        elif tc.find("skipped") is not None:
            status, msg = "SKIPPED", (tc.find("skipped").get("message") or "")
        else:
            status, msg = "PASSED", ""
        rows.append([module + ".py", func, param, status, tc.get("time", ""), msg.replace("\n", " ")[:300]])

    with open(CSV, "w", newline="", encoding="utf-8-sig") as f:  # utf-8-sig để Excel đọc đúng tiếng Việt
        w = csv.writer(f)
        w.writerow(["STT", "Mã TC", "File", "Hàm test", "Tham số", "Kết quả", "Thời gian (s)", "Thông báo lỗi"])
        for i, r in enumerate(rows, 1):
            w.writerow([i, f"TC{i:03d}", *r])

    total = len(rows)
    passed = sum(r[3] == "PASSED" for r in rows)
    print(f"\n=== Tổng {total} test case: {passed} PASSED, {total - passed} không đạt ===")
    print(f"Đã xuất danh sách: {CSV}")
    sys.exit(proc.returncode)


if __name__ == "__main__":
    main()

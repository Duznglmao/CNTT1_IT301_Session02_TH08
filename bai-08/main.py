"""Chương trình menu dòng lệnh kiểm tra voucher Lazada. Chạy: python main.py"""
from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm tổng giá trị; 2 k voucher phát gần nhất (mới nhất trước)."""
    print("1. Toàn bộ  2. k voucher gần nhất")
    choice = input("Chọn cách xem: ")

    match choice:
        case "1":
            if not vouchers:
                print("Lô voucher đang trống.")
                return
            for i, v in enumerate(vouchers, 1):
                print(f"{i}. {v[0]} | {v[1]}k")
            print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")
        case "2":
            k_text = input("Số voucher: ")
            try:
                k = int(k_text)
            except ValueError:
                print("Lỗi: Số voucher phải là số nguyên dương")
                return
            if k <= 0:
                print("Lỗi: Số voucher phải là số nguyên dương")
                return
            for v in vouchers[-k:][::-1]:
                print(f"{v[0]} | {v[1]}k")
        case _:
            print("Lựa chọn không hợp lệ.")


def issue_menu(vouchers):
    """Chức năng 2: hỏi mã và giá trị; in xác nhận hoặc "Lỗi: <thông báo>"."""
    code_text = input("Mã voucher: ")
    value_text = input("Giá trị (nghìn đồng): ")

    try:
        voucher = issue(vouchers, code_text, value_text)
    except ValueError as error:
        print("Lỗi:", error)
        return

    print(f"Đã phát {voucher[0]} trị giá {voucher[1]}k. Lô có {len(vouchers)} voucher.")


def duplicate_menu(vouchers):
    """Chức năng 3, menu phụ: chọn giải pháp; in "Mã trùng: <mã> (<k> lần), ..." hoặc "Không có mã trùng."."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ")

    match choice:
        case "1":
            duplicates = find_duplicates_v1(vouchers)
        case "2":
            duplicates = find_duplicates_v2(vouchers)
        case _:
            print("Lựa chọn không hợp lệ.")
            return

    if not duplicates:
        print("Không có mã trùng.")
        return

    parts = [f"{code} ({times} lần)" for code, times in duplicates]
    print("Mã trùng:", ", ".join(parts))


def benchmark_menu():
    """Chức năng 4: in bảng thời gian hai giải pháp với n = 1.000, 2.000, 4.000."""
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for n, ms1, ms2 in benchmark(SIZES):
        print(f"{n} | {ms1:.1f} | {ms2:.1f}")


def main():
    """Menu do-while mô phỏng bằng while True, điều kiện thoát đặt cuối thân lặp."""
    vouchers = make_vouchers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")

        match choice:
            case "1":
                view_menu(vouchers)
            case "2":
                issue_menu(vouchers)
            case "3":
                duplicate_menu(vouchers)
            case "4":
                benchmark_menu()
            case "5":
                print("Đã khóa lô voucher. Tạm biệt!")
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        if choice == "5":
            break


if __name__ == "__main__":
    main()

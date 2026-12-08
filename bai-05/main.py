
"""Chương trình menu dòng lệnh bảng thông báo Tiki."""
from thong_bao import (
    make_feed,
    push,
    latest,
    notice_at,
    bench_front,
    bench_index
)


FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def show_benchmark():
    """Menu phụ đo hiệu năng."""
    while True:
        print()
        print("===== ĐO SO SÁNH VỚI LIST =====")
        print("1. Đo thêm vào đầu")
        print("2. Đo đọc theo vị trí")
        print("3. Quay lại")

        choice = input("Chọn chức năng (1-3): ").strip()

        if choice == "1":
            rows = bench_front(FRONT_SIZES)

            print("\nn | list (ms) | danh sách liên kết (ms)")
            for n, list_ms, linked_ms in rows:
                print(f"{n} | {list_ms:.2f} | {linked_ms:.2f}")

        elif choice == "2":
            rows = bench_index(INDEX_SIZES)

            print("\nn | list (ms) | danh sách liên kết (ms)")
            for n, list_ms, linked_ms in rows:
                print(f"{n} | {list_ms:.2f} | {linked_ms:.2f}")

        elif choice == "3":
            break

        else:
            print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu chính."""
    feed = make_feed()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            try:
                k_text = input("Số thông báo: ")
                result = latest(feed, k_text)

                for i, text in enumerate(result, start=1):
                    print(f"{i}. {text}")

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            try:
                text = input("Nội dung: ")
                push(feed, text)
                print(f"Đã thêm. Có {feed.size} thông báo.")

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            try:
                i_text = input("Thứ tự: ")
                print(notice_at(feed, i_text))

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            show_benchmark()

        elif choice == "5":
            print("Cảm ơn bạn đã mua sắm trên Tiki!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()

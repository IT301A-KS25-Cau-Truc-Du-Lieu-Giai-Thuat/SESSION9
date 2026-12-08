
"""Chương trình menu dòng lệnh quầy thu ngân Co.opmart."""
from quay_thu_ngan import (
    make_store,
    join,
    serve,
    merge_v1,
    merge_v2,
    benchmark
)


SIZES = (500, 1000, 2000)


def show_menu():
    """In menu chính."""
    print()
    print("===== CO.OPMART - QUẦY THU NGÂN =====")
    print("1. Xem hai quầy")
    print("2. Khách vào quầy")
    print("3. Đóng quầy 2, chuyển khách sang quầy 1")
    print("4. Phục vụ khách")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu chính."""
    store = make_store()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("Quầy 1:", store.lanes[0].to_text())
            print("Quầy 2:", store.lanes[1].to_text())

        elif choice == "2":
            try:
                lane_text = input("Chọn quầy (1 hoặc 2): ")
                number = join(store, lane_text)

                print(
                    f"Khách số {number} vào quầy "
                    f"{lane_text.strip()}."
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            moved = merge_v2(
                store.lanes[0],
                store.lanes[1]
            )

            print(f"Đã chuyển {moved} khách sang quầy 1.")

            # Hiển thị hai quầy sau khi đóng quầy 2.
            print("Quầy 1:", store.lanes[0].to_text())
            print("Quầy 2:", store.lanes[1].to_text())

        elif choice == "4":
            try:
                lane_text = input("Chọn quầy (1 hoặc 2): ")
                number = serve(store, lane_text)

                print(
                    f"Quầy {lane_text.strip()} phục vụ "
                    f"khách số {number}."
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            rows = benchmark(SIZES)

            print(
                "\nn | giải pháp 1 (ms) | giải pháp 2 (ms)"
            )

            for n, time_v1, time_v2 in rows:
                print(
                    f"{n} | {time_v1:.2f} | {time_v2:.2f}"
                )

            # Chờ lựa chọn quay lại menu chính.
            check = input("Chọn chức năng (1-6): ").strip()

            if not check.isdigit():
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 1 đến 6."
                )

        elif choice == "6":
            print("Co.opmart cảm ơn quý khách!")
            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()

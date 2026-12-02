"""Chương trình sổ đơn The Coffee House."""
from bao_cao_ca import (
    DRINKS, make_orders, report_fast,
    add_order, find_order, benchmark,
)

SIZES = (5000, 10000, 20000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== THE COFFEE HOUSE HỒ CON RÙA - SỔ ĐƠN =====")
    print("1. Ghi đơn mới")
    print("2. Báo cáo cuối ca")
    print("3. Tra cứu đơn")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def add_menu(orders):
    for i, drink in enumerate(DRINKS, 1):
        print(f"{i}. {drink}")

    drink = input("Chọn món: ")
    cups = input("Số ly: ")
    order = add_order(orders, drink, cups)

    print(f"Đã ghi {order[0]}: {order[2]} ly {order[1]}.")


def report_menu(orders):
    if not orders:
        print("Ca này chưa có đơn nào.")
        return

    total, count, best, cups, recent = report_fast(orders, 3)
    print(f"Tổng: {total} ly, {count} món.")
    print(f"Bán chạy nhất: {best} ({cups} ly).")
    print("3 đơn gần nhất: " + ", ".join(recent))


def benchmark_menu():
    print("n | bản cũ (ms) | bản mới (ms)")
    previous = None

    for n, old, new in benchmark(SIZES):
        if previous is None:
            print(f"{n} | {old:.3f} | {new:.3f}")
        else:
            print(
                f"{n} | {old:.3f} (x{old / previous[0]:.1f})"
                f" | {new:.3f} (x{new / previous[1]:.1f})"
            )
        previous = (old, new)


def main():
    orders = make_orders()

    while True:
        try:
            show_menu()
            choice = input("Chọn chức năng (1-5): ").strip()

            if choice == "1":
                add_menu(orders)
            elif choice == "2":
                report_menu(orders)
            elif choice == "3":
                order = find_order(orders, input("Mã đơn: "))
                if order is None:
                    print("Không tìm thấy đơn.")
                else:
                    print(
                        f"{order[0]}: {order[2]} ly {order[1]}."
                    )
            elif choice == "4":
                benchmark_menu()
            elif choice == "5":
                print("Đã chốt ca. Hẹn gặp lại!")
                break
            else:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 1 đến 5."
                )

        except ValueError as error:
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nĐã chốt ca. Hẹn gặp lại!")
            break


if __name__ == "__main__":
    main()
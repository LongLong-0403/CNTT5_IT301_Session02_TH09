"""Đo thời gian report_fast trên 50.000 đơn."""
from time import perf_counter
from timeit import repeat
from statistics import median
from bao_cao_ca import make_big_orders, report_fast


def show_stats(label, values):
    print(
        f"{label} | {min(values):.3f}"
        f" | {max(values):.3f} | {median(values):.3f}"
    )


def main():
    # Tạo dữ liệu ngoài phần đo.
    orders = make_big_orders(50000)
    report_fast(orders, 3)  # Chạy làm nóng.

    samples = []
    for _ in range(20):
        start = perf_counter()
        report_fast(orders, 3)
        samples.append((perf_counter() - start) * 1000)

    batches = repeat(
        lambda: report_fast(orders, 3),
        repeat=5,
        number=10,
    )

    # Mỗi kết quả repeat là tổng thời gian của 10 lần gọi.
    per_call = [seconds * 1000 / 10 for seconds in batches]

    print("Cách đo | Nhỏ nhất | Lớn nhất | Trung vị (ms/lần)")
    show_stats("20 lần perf_counter", samples)
    show_stats("timeit.repeat", per_call)


if __name__ == "__main__":
    main()
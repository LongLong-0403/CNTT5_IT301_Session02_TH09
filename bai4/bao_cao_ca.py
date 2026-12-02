

import timeit

DRINKS = [
    "Cà phê sữa đá",
    "Trà đào cam sả",
    "Bạc xỉu",
    "Trà sữa oolong",
    "Cold brew",
]

SAMPLE_ORDERS = [
    ["TCH0001", "Bạc xỉu", 2],
    ["TCH0002", "Trà đào cam sả", 1],
    ["TCH0003", "Cà phê sữa đá", 3],
    ["TCH0004", "Bạc xỉu", 1],
    ["TCH0005", "Trà đào cam sả", 3],
    ["TCH0006", "Cold brew", 1],
]


def make_orders():
    """Có sẵn. Trả về bản sao sổ đơn mẫu."""
    return [o[:] for o in SAMPLE_ORDERS]


def make_big_orders(n):
    """Có sẵn. Sổ giả lập n đơn với 30 món khác nhau."""
    return [
        [f"TCH{k + 1:04d}", f"Món {(k * 7) % 30}", 1 + k % 4]
        for k in range(n)
    ]


def report_slow(orders, top):
    """Có sẵn. Bản cũ, giữ nguyên."""
    drinks = []
    for order in orders:
        if order[1] not in drinks:
            drinks = drinks + [order[1]]
    best, best_cups = None, 0
    for drink in drinks:
        cups = 0
        for order in orders:
            if order[1] == drink:
                cups += order[2]
        if cups > best_cups:
            best, best_cups = drink, cups
    total = 0
    for order in orders:
        total += order[2]
    recent = []
    for order in orders:
        recent.insert(0, order[0])
    while len(recent) > top:
        recent.pop()
    return total, len(drinks), best, best_cups, recent
def report_fast(orders, top):
    """Báo cáo không thay đổi sổ, giữ thứ tự ưu tiên khi bằng số ly."""
    drinks, counts = [], []
    total = 0

    # Gom số ly theo món, giữ thứ tự xuất hiện đầu tiên.
    for _, drink, cups in orders:
        total += cups
        try:
            index = drinks.index(drink)
        except ValueError:
            drinks.append(drink)
            counts.append(cups)
        else:
            counts[index] += cups

    best, best_cups = None, 0
    for drink, cups in zip(drinks, counts):
        if cups > best_cups:
            best, best_cups = drink, cups

    # Chỉ lấy những đơn cần hiển thị.
    limit = min(top, len(orders))
    recent = [
        orders[len(orders) - 1 - i][0]
        for i in range(limit)
    ]

    return total, len(drinks), best, best_cups, recent


def next_code(orders):
    """Sinh mã theo số đơn hiện có."""
    return f"TCH{len(orders) + 1:04d}"


def add_order(orders, drink_text, cups_text):
    """Kiểm tra dữ liệu rồi thêm đơn vào cuối sổ."""
    try:
        drink = int(drink_text)
        if not 1 <= drink <= len(DRINKS):
            raise ValueError
    except (ValueError, TypeError):
        raise ValueError("Món phải là số từ 1 đến 5") from None

    try:
        cups = int(cups_text)
        if not 1 <= cups <= 20:
            raise ValueError
    except (ValueError, TypeError):
        raise ValueError(
            "Số ly phải là số nguyên từ 1 đến 20"
        ) from None

    order = [next_code(orders), DRINKS[drink - 1], cups]
    orders.append(order)
    return order


def find_order(orders, code):
    """Tra cứu mã không phân biệt hoa thường."""
    code = code.strip().upper()
    for order in orders:
        if order[0].upper() == code:
            return order
    return None


def benchmark(sizes, number=1):
    """Đo thời gian trung bình mỗi lần gọi, đơn vị ms."""
    rows = []
    for n in sizes:
        orders = make_big_orders(n)

        old = timeit.timeit(
            lambda: report_slow(orders, 3),
            number=number,
        )
        new = timeit.timeit(
            lambda: report_fast(orders, 3),
            number=number,
        )

        rows.append((
            n,
            old * 1000 / number,
            new * 1000 / number,
        ))

    return rows
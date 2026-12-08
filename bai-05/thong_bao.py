
"""Nghiệp vụ bảng thông báo đơn hàng Tiki."""
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class NoticeFeed:
    """Danh sách liên kết đơn có head và size."""

    def __init__(self):
        self.head = None
        self.size = 0

    def add_first(self, value):
        """Thêm node vào đầu danh sách."""
        new_node = Node(value)

        # Node mới trỏ đến head cũ.
        new_node.next = self.head

        # Cập nhật head.
        self.head = new_node

        self.size += 1

    def get(self, index):
        """Lấy giá trị theo chỉ số bắt đầu từ 0."""
        if index < 0 or index >= self.size:
            raise IndexError("Chỉ số ngoài phạm vi")

        current = self.head
        count = 0

        # Duyệt đến vị trí cần tìm.
        while count < index:
            current = current.next
            count += 1

        return current.value


def make_feed():
    """Tạo bảng thông báo mẫu."""
    feed = NoticeFeed()

    for text in [
        "TK1001 đã xác nhận",
        "TK1001 đang giao",
        "TK1002 đã xác nhận",
        "TK1001 đã giao",
        "TK1003 đã xác nhận"
    ]:
        feed.add_first(text)

    return feed


def push(feed, text):
    """Thêm thông báo mới sau khi kiểm tra dữ liệu."""
    text = text.strip()

    if len(text) < 1 or len(text) > 60:
        raise ValueError(
            "Thông báo phải có từ 1 đến 60 ký tự"
        )

    feed.add_first(text)
    return text


def parse_count(text, low, high, message):
    """Kiểm tra số nguyên trong khoảng cho phép."""
    text = text.strip()

    if not text.isdigit() or not low <= int(text) <= high:
        raise ValueError(message)

    return int(text)


def latest(feed, k_text):
    """Lấy k thông báo mới nhất."""
    k = parse_count(
        k_text,
        1,
        10**18,
        "Số thông báo phải là số nguyên dương"
    )

    result = []
    current = feed.head
    count = 0

    while current is not None and count < k:
        result.append(current.value)
        current = current.next
        count += 1

    return result


def notice_at(feed, i_text):
    """Lấy thông báo theo thứ tự bắt đầu từ 1."""
    if not i_text.strip().isdigit():
        raise ValueError(
            f"Thứ tự phải từ 1 đến {feed.size}"
        )

    index = int(i_text.strip())

    if index < 1 or index > feed.size:
        raise ValueError(
            f"Thứ tự phải từ 1 đến {feed.size}"
        )

    return feed.get(index - 1)


def bench_front(sizes, number=1):
    """Đo thời gian thêm n phần tử vào đầu."""
    rows = []

    for n in sizes:

        # Đo Python list.
        def add_list():
            items = []

            for i in range(n):
                items.insert(0, i)

        # Đo danh sách liên kết.
        def add_linked():
            feed = NoticeFeed()

            for i in range(n):
                feed.add_first(i)

        list_time = timeit.timeit(
            add_list, number=number
        ) * 1000 / number

        linked_time = timeit.timeit(
            add_linked, number=number
        ) * 1000 / number

        rows.append((n, list_time, linked_time))

    return rows


def bench_index(sizes, probes=200, number=1):
    """Đo thời gian đọc các vị trí rải đều."""
    rows = []

    for n in sizes:

        # Dựng dữ liệu ngoài phần đo.
        items = list(range(n))

        feed = NoticeFeed()
        for i in range(n):
            feed.add_first(i)

        # Các vị trí cần đọc.
        positions = [
            i * (n - 1) // (probes - 1)
            for i in range(probes)
        ] if probes > 1 else [n // 2]

        def read_list():
            for i in positions:
                items[i]

        def read_linked():
            for i in positions:
                feed.get(i)

        list_time = timeit.timeit(
            read_list, number=number
        ) * 1000 / number

        linked_time = timeit.timeit(
            read_linked, number=number
        ) * 1000 / number

        rows.append((n, list_time, linked_time))

    return rows

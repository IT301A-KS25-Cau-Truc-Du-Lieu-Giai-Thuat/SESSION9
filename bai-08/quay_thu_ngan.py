
"""Nghiệp vụ gộp hàng chờ quầy thu ngân Co.opmart."""
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Lane:
    """Danh sách liên kết đơn có head và tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def add_last(self, value):
        """Thêm value sau tail."""
        node = Node(value)

        if self.head is None:
            self.head = node
        else:
            self.tail.next = node

        self.tail = node

    def remove_first(self):
        """Lấy giá trị ở head."""
        if self.head is None:
            raise IndexError(
                "danh sách rỗng, không có phần tử để lấy"
            )

        value = self.head.value
        self.head = self.head.next

        if self.head is None:
            self.tail = None

        return value

    def to_text(self):
        """Chuyển hàng chờ thành chuỗi."""
        parts = []
        current = self.head

        while current is not None:
            parts.append(str(current.value))
            current = current.next

        return " -> ".join(parts + ["None"])


class Store:
    """Quản lý hai quầy thu ngân."""

    def __init__(self):
        self.lanes = (Lane(), Lane())
        self.next_number = 101


def make_store():
    """Tạo dữ liệu mẫu."""
    store = Store()

    for number, lane in [
        (101, 0), (102, 1), (103, 1), (104, 0),
        (105, 0), (106, 1), (107, 1), (108, 1),
        (109, 0), (110, 1)
    ]:
        store.lanes[lane].add_last(number)

    store.next_number = 111
    store.lanes[1].remove_first()

    return store


def make_big_lanes(n):
    """Tạo hai hàng chờ giả lập."""
    a, b = Lane(), Lane()

    for k in range(n):
        a.add_last(2 * k)
        b.add_last(2 * k + 1)

    return a, b


def lane_index(text):
    """Kiểm tra và chuyển số quầy thành chỉ số."""
    text = text.strip()

    if text not in ("1", "2"):
        raise ValueError("Quầy phải là 1 hoặc 2")

    return int(text) - 1


def join(store, lane_text):
    """Cấp số thứ tự mới và thêm khách vào cuối quầy."""
    index = lane_index(lane_text)

    number = store.next_number

    store.lanes[index].add_last(number)

    store.next_number += 1

    return number


def serve(store, lane_text):
    """Phục vụ khách đầu hàng của quầy được chọn."""
    index = lane_index(lane_text)

    lane = store.lanes[index]

    if lane.head is None:
        raise ValueError(
            f"Quầy {index + 1} không có khách"
        )

    return lane.remove_first()


def merge_v1(a, b):
    """
    Giải pháp 1: Lấy từng node của b và chèn
    vào đúng vị trí trong a.
    """
    moved = 0

    while b.head is not None:

        # Lấy node đầu tiên của quầy b.
        node = b.head
        b.head = node.next

        if b.head is None:
            b.tail = None

        node.next = None

        # Nếu quầy a đang rỗng.
        if a.head is None:
            a.head = node
            a.tail = node

        # Nếu node lớn hơn tất cả khách trong a.
        elif node.value >= a.tail.value:
            a.tail.next = node
            a.tail = node

        else:
            previous = None
            current = a.head

            # Tìm vị trí chèn phù hợp.
            while (
                current is not None
                and current.value <= node.value
            ):
                previous = current
                current = current.next

            # Chèn vào đầu.
            if previous is None:
                node.next = a.head
                a.head = node

            # Chèn vào giữa.
            else:
                node.next = current
                previous.next = node

        moved += 1

    # Đảm bảo quầy b rỗng.
    b.head = None
    b.tail = None

    return moved


def merge_v2(a, b):
    """
    Giải pháp 2: Dùng hai con trỏ để gộp
    hai danh sách đã được sắp xếp.
    """
    current_a = a.head
    current_b = b.head

    result_head = None
    result_tail = None

    # Số khách cần chuyển chính là số node ban đầu của b.
    moved = 0

    # So sánh hai node đầu chưa được xử lý.
    while current_a is not None and current_b is not None:

        if current_a.value <= current_b.value:
            selected = current_a
            current_a = current_a.next

        else:
            selected = current_b
            current_b = current_b.next
            moved += 1

        # Tách node khỏi liên kết cũ.
        selected.next = None

        # Nối node vào cuối danh sách kết quả.
        if result_head is None:
            result_head = selected
            result_tail = selected

        else:
            result_tail.next = selected
            result_tail = selected

    # Nối phần còn lại của quầy a.
    if current_a is not None:

        if result_head is None:
            result_head = current_a
        else:
            result_tail.next = current_a

        result_tail = a.tail

    # Nối phần còn lại của quầy b.
    if current_b is not None:

        current = current_b

        # Đếm các node còn lại của quầy b.
        while current is not None:
            moved += 1
            current = current.next

        if result_head is None:
            result_head = current_b
        else:
            result_tail.next = current_b

        result_tail = b.tail

    # Cập nhật head và tail quầy a.
    a.head = result_head
    a.tail = result_tail

    # Xóa liên kết quầy b.
    b.head = None
    b.tail = None

    return moved


def benchmark(sizes, number=1):
    """
    Đo thời gian hai giải pháp.
    Thời gian tạo dữ liệu không được tính.
    """
    rows = []

    for n in sizes:

        # Tạo dữ liệu trước khi đo.
        pairs_v1 = [
            make_big_lanes(n)
            for _ in range(number)
        ]

        pairs_v2 = [
            make_big_lanes(n)
            for _ in range(number)
        ]

        # Chạy giải pháp 1 trên các cặp dữ liệu mới.
        def run_v1():
            for a, b in pairs_v1:
                merge_v1(a, b)

        # Chạy giải pháp 2 trên các cặp dữ liệu mới.
        def run_v2():
            for a, b in pairs_v2:
                merge_v2(a, b)

        time_v1 = timeit.timeit(
            run_v1,
            number=1
        ) * 1000 / number

        time_v2 = timeit.timeit(
            run_v2,
            number=1
        ) * 1000 / number

        rows.append((n, time_v1, time_v2))

    return rows

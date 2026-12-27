"""Bảng giá khuyến mãi cuối tuần của Co.opmart: xếp giá tăng dần bằng Merge sort tự viết trên list mới."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên sản phẩm, giá khuyến mãi đồng) theo thứ tự ngành hàng gửi lên."""
    return [("Sữa tươi 1L", 32000), ("Gạo ST25 5kg", 165000), ("Nước mắm 500ml", 39000),
            ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Bánh quy", 39000)]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 5000000; sai thì ValueError."""
    text = text.strip()
    # isdecimal loại luôn số âm, số thập phân, chữ và chuỗi rỗng
    if not text.isdecimal() or not 1000 <= int(text) <= 5000000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    return int(text)


def find_index(items, name):
    """Vị trí sản phẩm có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    key = name.strip().casefold()
    for i, (item_name, _) in enumerate(items):
        if item_name.strip().casefold() == key:
            return i
    return -1


def add_item(items, name, price_text):
    """Thêm sản phẩm vào cuối; trả tên đã bỏ khoảng trắng."""
    name = name.strip()
    if not name:
        raise ValueError("Tên sản phẩm không được để trống")
    if find_index(items, name) != -1:
        raise ValueError("Sản phẩm đã có: " + name)
    # kiểm tra giá xong mới thêm, nên lỗi không làm đổi bảng
    items.append((name, check_price(price_text)))
    return name


def update_price(items, name, price_text):
    """Đổi giá sản phẩm đã có; trả (tên, giá cũ, giá mới)."""
    index = find_index(items, name)
    if index == -1:
        raise ValueError("Không có sản phẩm " + name.strip())
    new_price = check_price(price_text)
    stored_name, old_price = items[index]
    items[index] = (stored_name, new_price)
    return stored_name, old_price, new_price


def comes_first(x, y):
    """True nếu x đứng trước hoặc ngang y: giá nhỏ hơn, cùng giá thì tên nhỏ hơn hoặc bằng."""
    # so sánh tuple: giá trước, cùng giá mới đến tên
    return (x[1], x[0].casefold()) <= (y[1], y[0].casefold())


def merge_sort_items(items):
    """List MỚI xếp giá tăng dần, cùng giá theo tên; Merge sort tự viết (cắt tại len // 2); không sửa items."""
    # cơ sở: 0 hoặc 1 phần tử đã có thứ tự, trả bản sao
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort_items(items[:mid])
    right = merge_sort_items(items[mid:])
    # trộn hai nửa đã xếp
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if comes_first(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def cheapest(items, k_text):
    """k sản phẩm rẻ nhất (k từ 1 đến số sản phẩm), theo thứ tự tăng dần."""
    k_text = k_text.strip()
    if not k_text.isdecimal() or not 1 <= int(k_text) <= len(items):
        raise ValueError("Số sản phẩm phải từ 1 đến %d" % len(items))
    return merge_sort_items(items)[:int(k_text)]

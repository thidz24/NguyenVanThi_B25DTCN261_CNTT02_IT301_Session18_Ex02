# Phân tích và thiết kế: bảng giá khuyến mãi Co.opmart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng giá | Không | Các dòng `k. <tên> - <giá> đ`, giá tăng dần, cùng giá theo tên | Cùng giá: Bánh quy đứng trước Nước mắm 500ml. Bảng gốc không đổi. Một sản phẩm: trả list mới |
| 2. Thêm sản phẩm | Tên (str), giá (str, đổi sang int) | `Đã thêm <tên>` | `Lỗi: Tên sản phẩm không được để trống`; `Lỗi: Sản phẩm đã có: <tên>`; `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000`. Lỗi thì bảng không đổi |
| 3. Đổi giá | Tên (str), giá mới (str) | `Đã đổi giá <tên>: <cũ> -> <mới>` | `Lỗi: Không có sản phẩm <tên>`; lỗi giá như trên |
| 4. Xem k rẻ nhất | k (str, đổi sang int) | k dòng đầu của bảng đã xếp | `Lỗi: Số sản phẩm phải từ 1 đến <n>` (0, số âm, lớn hơn n, chữ, rỗng) |
| 5. Thoát | Không | `Đang có <n> sản phẩm. Tạm biệt!` | Không có |
| Menu | Lựa chọn (str) | Chạy chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Đợt khuyến mãi lớn (50.000 sản phẩm): Merge sort xếp xong trong giới hạn 3 giây, không dùng `sort()`, `sorted()`.

## 2. Luồng chương trình

```
items = make_items()
lặp:
    in menu, đọc lựa chọn
    nếu 1: in merge_sort_items(items)
    nếu 2: đọc tên, giá; add_item; in "Đã thêm"
    nếu 3: đọc tên, giá; update_price; in "Đã đổi giá"
    nếu 4: đọc k; in cheapest(items, k)
    nếu 5: thoát vòng lặp
    khác: báo lựa chọn không hợp lệ
    nếu có ValueError: in "Lỗi: ..." rồi quay lại menu
in số sản phẩm, tạm biệt
```

## 3. Merge sort: giải thuật, lưu đồ, cây chia trên 6 sản phẩm

- **B1 (cơ sở):** nếu `len(items) <= 1`, trả `list(items)`.
- **B2 (chia):** `mid = len(items) // 2`.
- **B3:** xếp nửa trái `items[:mid]` bằng đệ quy.
- **B4:** xếp nửa phải `items[mid:]` bằng đệ quy.
- **B5 (trộn):** so phần tử đầu chưa lấy của hai nửa, lấy phần tử đứng trước (giá, rồi tên). Một nửa hết thì nối phần còn lại của nửa kia.

```mermaid
flowchart TD
    A([merge_sort_items]) --> B{len <= 1?}
    B -- Đúng --> C([Trả bản sao])
    B -- Sai --> D[mid = len // 2]
    D --> E[Xếp nửa trái] --> F[Xếp nửa phải] --> G{Cả hai nửa còn phần tử?}
    G -- Đúng --> H[Lấy phần tử đứng trước vào result] --> G
    G -- Sai --> I[Nối phần còn lại] --> J([Trả result])
```

Ký hiệu: Sữa 32000, Gạo 165000, Mắm 39000, Dầu 52000, Mì 105000, Bánh 39000.

**Cây chia**

```
[Sữa, Gạo, Mắm, Dầu, Mì, Bánh]
├── [Sữa, Gạo, Mắm]
│   ├── [Sữa]
│   └── [Gạo, Mắm]
│       ├── [Gạo]
│       └── [Mắm]
└── [Dầu, Mì, Bánh]
    ├── [Dầu]
    └── [Mì, Bánh]
        ├── [Mì]
        └── [Bánh]
```

**Các lần trộn (theo thứ tự chạy)**

| Lần | Trái | Phải | Kết quả |
|---|---|---|---|
| 1 | [Gạo] | [Mắm] | [Mắm, Gạo] |
| 2 | [Sữa] | [Mắm, Gạo] | [Sữa, Mắm, Gạo] |
| 3 | [Mì] | [Bánh] | [Bánh, Mì] |
| 4 | [Dầu] | [Bánh, Mì] | [Bánh, Dầu, Mì] |
| 5 | [Sữa, Mắm, Gạo] | [Bánh, Dầu, Mì] | [Sữa, Bánh, Mắm, Dầu, Mì, Gạo] |

Ở lần 5, Mắm và Bánh cùng 39000 nên so tên: "bánh quy" đứng trước "nước mắm 500ml".

## 4. Ba câu hỏi kiểm tra đệ quy

1. **Có trường hợp cơ sở không?** Có: `len(items) <= 1` thì trả bản sao, không gọi đệ quy nữa.
2. **Mỗi lần gọi có tiến gần cơ sở không?** Có: khi `len >= 2`, cả hai nửa đều không rỗng và ngắn hơn list ban đầu.
3. **Giả sử lời gọi con đúng, kết quả hiện tại có đúng không?** Có: hai nửa đã xếp đúng, bước trộn luôn lấy phần tử nhỏ nhất còn lại nên result đúng thứ tự và đủ phần tử.

**Nếu viết cơ sở là `len(items) == 1`:** list rỗng không khớp cơ sở. `mid = 0`, nửa phải `items[0:]` vẫn rỗng, hàm gọi lại chính nó mãi và dừng bằng `RecursionError`.

## 5. Big-O và so sánh với Selection sort

- **Thời gian Merge sort:** O(n log n). Có khoảng log₂n tầng chia, mỗi tầng cắt và trộn tổng cộng n phần tử.
- **Bộ nhớ phụ:** O(n) cho các list con và result, cộng O(log n) cho ngăn xếp đệ quy.
- **Selection sort:** O(n²) thời gian, O(1) bộ nhớ phụ.

Với n = 50.000: Selection sort cần n(n−1)/2 ≈ 1,25 tỷ phép so sánh. Merge sort cần tối đa khoảng n × 16 = 800.000 phép so sánh, ít hơn hơn 1.500 lần. Vì vậy Merge sort xong nhanh còn Selection sort thì rất lâu.

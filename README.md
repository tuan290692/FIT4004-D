# Ứng dụng Quản lý Thư viện Thu nhỏ (Console - Python)

Bài tập Project học phần **Cấu trúc dữ liệu và giải thuật** (`FIT4004-D`) – Trường Đại học Đại Nam.

## Thông tin sinh viên

- **Họ và tên:** Trần Anh Tuấn
- **Mã sinh viên:** 0379101073
- **Lớp:** D0825HNCNA1

---

## Giới thiệu bài toán

Chương trình mô phỏng một hệ thống quản lý thư viện đơn giản chạy trên giao diện dòng lệnh (console) bằng Python thuần, không dùng thư viện ngoài. Toàn bộ cấu trúc dữ liệu và thuật toán sắp xếp đều được tự cài đặt lại bằng class/hàm để trực tiếp áp dụng kiến thức đã học trên lớp.

Khi khởi động, chương trình tự nạp sẵn **8 đầu sách mẫu** (mã từ `101` đến `108`) để có thể chạy thử ngay các chức năng mà không cần nhập lại từ đầu.

## Các chức năng chính và cấu trúc dữ liệu sử dụng

1. **Quản lý sách (`DanhSachSach` – Danh sách liên kết đơn)**
   - Thêm sách mới (kiểm tra mã sách nguyên dương không trùng, tên sách/tác giả không để trống, năm xuất bản 1900–2026, số lượng > 0 và đồng bộ sang cây BST).
   - Xóa sách theo mã sách (chặn xóa nếu sách đang có người mượn; xóa đồng thời ở cả danh sách liên kết và cây BST).
   - Tìm kiếm sách theo tên sách hoặc tên tác giả (không phân biệt hoa thường, không cho nhập từ khóa rỗng).
   - Hiển thị toàn bộ danh sách sách hiện có.

2. **Quản lý mượn sách (`HangDoiMuon` – Hàng đợi Queue, FIFO)**
   - Đăng ký yêu cầu mượn sách vào cuối hàng đợi (`enqueue`, kiểm tra tên người mượn không rỗng).
   - Xử lý yêu cầu ở đầu hàng đợi (`dequeue`), kiểm tra tồn kho, tự động trừ số lượng sách và ghi nhận vào danh sách đang mượn (`dang_muon`).
   - Xem danh sách người đang chờ mượn.

3. **Quản lý trả sách (`NganXepTra` – Ngăn xếp Stack, LIFO)**
   - Kiểm tra người trả có đúng đang mượn mã sách đó trong `dang_muon` hay không; nếu hợp lệ thì cộng lại số lượng vào kho và đẩy bản ghi kèm thời gian trả lên đỉnh ngăn xếp (`push`).
   - Lấy/xem lượt trả gần nhất (`pop`).
   - Xem toàn bộ lịch sử trả sách từ gần nhất trở về trước.

4. **Quản lý danh mục theo mã (`CayBST` – Cây nhị phân tìm kiếm)**
   - Thêm nút và tìm kiếm theo mã sách bằng vòng lặp (tránh lỗi `RecursionError` khi cây bị lệch với dữ liệu lớn), hiển thị số bước so sánh thực tế.
   - Xóa nút theo mã (xử lý đủ 3 trường hợp: 0 con, 1 con, 2 con).
   - Duyệt cây theo 3 thứ tự: `Inorder (LNR)` (in ra mã tăng dần), `Preorder (NLR)` và `Postorder (LRN)`.

5. **Sắp xếp sách và so sánh hiệu năng**
   - Hỗ trợ sắp xếp theo **Tên sách** hoặc **Năm xuất bản**.
   - Cài đặt 4 thuật toán:
     - `Bubble Sort` (Sắp xếp nổi bọt)
     - `Selection Sort` (Sắp xếp chọn)
     - `Insertion Sort` (Sắp xếp chèn)
     - `Merge Sort` (Sắp xếp trộn – thuật toán tự đề xuất)
   - Có chế độ chạy riêng từng thuật toán hoặc chạy so sánh cả 4 thuật toán cùng lúc, in ra **số phép so sánh**, **số phép gán** và **thời gian chạy (ms)**.

---

## Cấu trúc thư mục

```text
.
├── quan_ly_thu_vien.py    # Mã nguồn chính của chương trình
└── README.md              # Tài liệu mô tả và hướng dẫn chạy
```

## Yêu cầu môi trường & Cách chạy

- **Yêu cầu:** Python 3.8 trở lên (không cần cài thêm thư viện ngoài).
- **Cách chạy chương trình:**

```bash
python quan_ly_thu_vien.py
```

Sau khi chạy, chọn các phím từ `1` đến `5` tương ứng với từng nhóm chức năng trên menu, hoặc nhập `0` để thoát.

---

## Tóm tắt độ phức tạp

| Cấu trúc / Thuật toán | Thao tác chính | Tốt nhất | Trung bình | Xấu nhất | Bộ nhớ phụ |
| :--- | :--- | :---: | :---: | :---: | :---: |
| Danh sách liên kết đơn | Thêm cuối / Tìm / Xóa | `O(1)` | `O(n)` | `O(n)` | `O(1)` |
| Queue (Linked List) | Enqueue / Dequeue | `O(1)` | `O(1)` | `O(1)` | `O(1)` |
| Stack (Linked List) | Push / Pop | `O(1)` | `O(1)` | `O(1)` | `O(1)` |
| Cây BST | Thêm / Tìm / Xóa theo mã | `O(1)` | `O(log n)` | `O(n)` | `O(1)` / `O(h)` |
| Cây BST | Duyệt In / Pre / Postorder | `O(n)` | `O(n)` | `O(n)` | `O(h)` |
| Bubble Sort | Sắp xếp mảng | `O(n)` | `O(n²)` | `O(n²)` | `O(1)` |
| Selection Sort | Sắp xếp mảng | `O(n²)` | `O(n²)` | `O(n²)` | `O(1)` |
| Insertion Sort | Sắp xếp mảng | `O(n)` | `O(n²)` | `O(n²)` | `O(1)` |
| Merge Sort (tự đề xuất) | Sắp xếp mảng | `O(n log n)` | `O(n log n)` | `O(n log n)` | `O(n)` |

*Ghi chú:* Riêng thêm cuối luôn là `O(n)` khi danh sách không rỗng vì không dùng con trỏ `tail`; `O(1)` tốt nhất chỉ áp dụng cho tìm và xóa ở đầu danh sách.

## Ghi chú

- Dữ liệu hiện được lưu trên bộ nhớ trong khi chương trình chạy (tắt đi mở lại sẽ nạp lại 8 đầu sách mẫu).

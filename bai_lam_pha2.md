# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 05
- **Họ tên:** Trần Phạm Minh Cường
- **Lớp:** CNT6
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** ChatGPT
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**https://chatgpt.com/share/6b21febb-3078-83ec-87d5-72b82a6ff76f

## 4.6. Khách rời hàng chờ

> Chấm trực tiếp trên file glowhair/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file glowhair/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                       [100%]
2 passed in 0.03s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("KH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có KH-111, khách đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng KH-111, KH-222, KH-333; khách cuối rời hàng, sau đó thêm KH-444
   roi_hang trả True; to_list() = ['KH-111', 'KH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm KH-444: to_list() = ['KH-111', 'KH-222', 'KH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng KH-111, KH-222; gọi roi_hang("KH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['KH-111', 'KH-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp                                        | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
| ------------------------------------------------- | ----------------------- | ---------------- |
| TH1. Hàng rỗng                                    | Đúng                    |                  |
| TH2. Hàng chỉ có 1 khách, khách đó rời hàng       | Đúng                    |                  |
| TH3. Khách cuối rời hàng, sau đó thêm 1 khách mới | Đúng                    |                  |
| TH4. Mã khách không có trong hàng                 | Đúng                    |                  |

### b) Độ phức tạp của roi_hang

| Bước                                                   | Độ phức tạp (xấu nhất) | Lý do (một câu)                              |
| ------------------------------------------------------ | ---------------------- | -------------------------------------------- |
| Tìm node có giá trị value                              | O(n)                   | Có thể phải duyệt hết hàng đợi.              |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)                   | Chỉ cần cập nhật liên kết và các thuộc tính. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm vì vẫn phải duyệt các node để tìm khách cần xóa. Độ phức tạp của cả hàm vẫn là O(n).

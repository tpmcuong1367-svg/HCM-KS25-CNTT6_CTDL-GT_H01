# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 05
- **Họ tên:** Trần Phạm Minh Cường
- **Lớp:** CNTT6
- **Link repository:**
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):**3.10

## 4.1. Phân tích độ phức tạp

| Hàm       | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                |
| --------- | -------------------------------- | ------------------------------------------------------------------------------ |
| tim_khach | O(n)                             | Trường hợp xấu nhất phải duyệt hết n khách                                     |
| loc_trung | O(n²)                            | Vòng lặp duyệt n khách, mỗi lần kiểm tra mã trong list ket_qua có thể tốn O(n) |
| goi_het   | O(n²)                            | Mỗi lần pop(0) phải dịch các phần tử còn lại, tổng số lượt dịch tăng theo n²   |

## 4.2. Hàng khách chờ cắt tóc

> Chấm trực tiếp trên file glowhair/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch hẹn có nút Hoàn tác

> Chấm trực tiếp trên file glowhair/lich_hen.py.

- [x] huy_hen
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file glowhair/lich_hen.py.

- [x] hoan_tac đẩy thao tác vào \_lam_lai
- [x] lam_lai
- [x] dat_hen, huy_hen xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file glowhair/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
ABBA

```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range

```

### b) Nguyên nhân

Mã ABBA có độ dài chẵn nên sau các lần đệ quy sẽ còn chuỗi rỗng. Điều kiện dừng cũ chỉ kiểm tra độ dài bằng 1, dẫn đến truy cập ma[0] và gây lỗi.

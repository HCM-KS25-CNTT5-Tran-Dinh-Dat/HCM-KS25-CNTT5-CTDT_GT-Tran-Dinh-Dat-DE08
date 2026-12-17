# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:**
- **Lớp:**
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**

## 4.6. Đơn giặt rời hàng chờ

> Chấm trực tiếp trên file cleanpro/hang_doi.py (phương thức roi_hang).

- [ ] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file cleanpro/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
(Dán kết quả vào đây – xoá dòng này)
PS C:\Users\Admin\Downloads\HCM-KS25-CNTT5-Tran Dinh Dat-DE08\starter-kit\starter-kit-pha2\cleanpro> python -m pytest -q 
test_roi_hang.py
..                                                                                                                [100%]
=================================================== warnings summary ===================================================
..\..\..\..\..\AppData\Local\Programs\Python\Python314\Lib\site-packages\anyio\pytest_plugin.py:14
  C:\Users\Admin\AppData\Local\Programs\Python\Python314\Lib\site-packages\anyio\pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
2 passed, 1 warning in 0.03s
PS C:\Users\Admin\Downloads\HCM-KS25-CNTT5-Tran Dinh Dat-DE08\starter-kit\starter-kit-pha2\cleanpro> 

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
(Dán toàn bộ kết quả vào đây – xoá dòng này)

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | | |
| TH2. Hàng chỉ có 1 đơn giặt, đơn giặt đó rời hàng | | |
| TH3. Đơn giặt cuối rời hàng, sau đó thêm 1 đơn giặt mới | | |
| TH4. Mã đơn giặt không có trong hàng | | |


TH1. Hàng rỗng, gọi roi_hang("DG-111")
   roi_hang trả False; to_list() = []; size() = None; head is None: True; tail is None: True
TH2. Hàng chỉ có DG-111, đơn giặt đó rời hàng
   roi_hang trả True; to_list() = []; size() = None; head is None: True; tail is None: True
TH3. Hàng DG-111, DG-222, DG-333; đơn giặt cuối rời hàng, sau đó thêm DG-444
   roi_hang trả True; to_list() = ['DG-111', 'DG-222']; size() = None; head is None: False; tail is None: False
   Sau khi thêm DG-444: to_list() = ['DG-111', 'DG-222', 'DG-444']; size() = None; head is None: False; tail is None: False
TH4. Hàng DG-111, DG-222; gọi roi_hang("DG-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['DG-111', 'DG-222']; size() = None; head is None: False; tail is None: False
### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | | |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | | |

- **Tìm node có giá trị `value`:** $O(n)$ — Trường hợp xấu nhất phải duyệt tuần tự qua cả $n$ node từ đầu đến cuối hàng khi phần tử nằm ở cuối hoặc không tồn tại.
- **Gỡ node đó (đã biết node đứng trước):** $O(1)$ — Chỉ cần thực hiện vài phép cập nhật con trỏ liên kết (`head`, `tail`, `.next`) và giảm `_size`, không phụ thuộc vào $n$.
- **Đổi sang danh sách liên kết đôi:** Độ phức tạp tổng thể của `roi_hang` **không giảm** (vẫn là $O(n)$), vì dù thao tác gỡ node không cần biến `prev` đi kèm, bước tìm node có giá trị `value` vẫn phải duyệt tuyến tính tối đa $n$ phần tử trong trường hợp xấu nhất.


Thông tin đoạn chat gemini:https://share.gemini.google/NlVVqWvhFf7X
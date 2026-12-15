# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

> Lưu ý: Phần 1 (`ctdl.py`, `lich_sac.py`, `test_cua_toi.py`) thuộc mức **AI-0** (tự làm và tự hiểu giải thích từng dòng mã). Bảng dưới đây ghi nhận phần hỗ trợ cho Phần 2 (AI-1, AI-2).

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity | [Dán link chia sẻ cuộc trò chuyện] | Phần 2: FR-05 – FR-11 (`tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, `ai_thong_ke.py`) |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `ds = [{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "dang_sac"}]` → `30`; `ds = []` → `0` | Đúng hoàn toàn với yêu cầu, độ phức tạp O(n), mã ngắn gọn rõ ràng và không sửa danh sách đầu vào. |
| ai_bo_phien_xong | Sửa (viết `bo_phien_xong`) | `ds = [{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "xong"}, {"bien_so": "51K-333.33", "kwh": 15, "trang_thai": "dang_sac"}]` → `ai_bo_phien_xong(ds)` trả về `51K-222.22` (bị bỏ sót do 2 phiên `"xong"` đứng kề nhau) và làm `len(ds)` giảm từ 3 xuống 2. Bản sửa `bo_phien_xong(ds)` trả về đúng chỉ `51K-333.33` và giữ nguyên `ds`. | Vừa lặp vừa `remove` trên cùng một list làm lệch chỉ số dẫn đến bỏ sót phần tử, vi phạm yêu cầu không sửa đầu vào và chạy O(n²) thay vì O(n). |
| ai_dem_luot | Loại bỏ | Thử đúng với `["51K-111.11", "30A-222.22", "51K-111.11"]` → `[("51K-111.11", 2), ("30A-222.22", 1)]`, nhưng đo thời gian trên danh sách biển số khác nhau: `n = 1000` mất `23.3 ms`, `n = 2000` mất `83.6 ms` (tăng ~3,6 lần khi `n` gấp đôi). | Tuy trả về đúng kết quả nhưng thuật toán O(n²) quá chậm khi dữ liệu lớn do dựng lại list tạm ở mỗi vòng lặp và gọi `.count()` lặp lại; không nên dùng trực tiếp mà nên loại bỏ để thay bằng cách đếm O(n) (dùng `dict` khi ngoài ràng buộc C-03) hoặc O(n log n). |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

**Trường hợp 1 – Điều kiện gọi xe luân phiên trong `TramSac.goi_xe()` (FR-06):**
- **Vấn đề có thể sai:** Nếu kiểm tra điều kiện bằng dấu bằng `self._lien_tiep == TOI_DA_UU_TIEN_LIEN_TIEP` thay vì `>=`:
- **Dữ liệu thử làm lộ lỗi:** Cho 5 xe ưu tiên `U1..U5` vào khi hàng thường đang rỗng, gọi liên tiếp 4 xe (`U1..U4`) thì `_lien_tiep` lên thành `4`. Sau đó mới có 1 xe thường `T1` đến. Ở lần gọi thứ 5, nếu dùng `== 3` thì `4 == 3` sai nên chương trình vẫn gọi tiếp `U5` thay vì gọi `T1`.
- **Cách sửa:** Dùng điều kiện `self._lien_tiep >= TOI_DA_UU_TIEN_LIEN_TIEP and not self.hang_thuong.is_empty()` để đảm bảo ngay khi hàng thường có xe sau >= 3 xe ưu tiên liên tiếp thì xe thường được gọi và `_lien_tiep` đặt lại về `0`.

**Trường hợp 2 – Các trường hợp biên đã dùng để kiểm chứng Phần 2:**
- Kiểm tra nhập pin dạng số âm (`"-1"`), vượt ngưỡng (`"101"`), số thực (`"15.5"`), ký tự rỗng (`""`), chuỗi chữ (`"abc"`), kiểu `bool` (`True`/`False`) và biên pin `19` (ưu tiên) so với `20` (thường).
- Kiểm tra menu chức năng 1 luôn đọc đủ cả biển số và phần trăm pin trước khi gọi `tram.xe_den(...)` để không làm lệch luồng nhập liệu khi biển số sai; kiểm tra chức năng 5 không in dòng `Lịch sạc:` khi báo lỗi biển số sai hoặc trùng lịch, còn chức năng 6 vẫn in `Lịch sạc:` khi xe không có trong lịch theo đúng mục 3.2 SRS.
- Kiểm tra `tien_sac` bằng AST để xác nhận không dùng vòng lặp, comprehension, `sum`, `map`, `reduce`, và thử với bảng giá tuỳ biến 1 bậc và 4 bậc.

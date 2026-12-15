# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** [Điền họ tên sinh viên]
- **Lớp:** [Điền tên lớp]
- **Link repository:** [Điền link repository GitHub]
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Apple M1, macOS 26.7.2 (arm64), Python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`, `_size`) | `enqueue` O(1), `dequeue` O(1), kiểm tra trùng khi `xe_den` O(n) | Đảm bảo quy tắc vào trước ra trước (FIFO), thêm cuối và lấy đầu đều O(1), tuân thủ ràng buộc C-02 tự cài bằng Node. | `list` (vì `pop(0)` tốn O(n) do phải dịch toàn bộ phần tử còn lại); `LinkedStack` (sai quy tắc LIFO). |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) và biến đếm `_lien_tiep` | `goi_xe` O(1), `so_xe_cho` O(1) | Tách biệt rõ hai mức ưu tiên theo ngưỡng pin 20%, kết hợp biến đếm để sau tối đa 3 xe ưu tiên liên tiếp gọi 1 xe thường giúp tránh xe thường bị chờ vô hạn. | Một hàng đợi duy nhất trộn chung hai loại xe (mỗi lần gọi xe phải duyệt tìm xe ưu tiên O(n), khó kiểm soát quy tắc luân phiên 3-1). |
| Xe rời hàng chờ (FR-07) | `LinkedQueue.roi_hang` (duyệt tuyến tính bằng hai con trỏ `truoc`, `hien_tai`) | `roi_hang` O(n) | Tìm và gỡ node ở đầu, giữa, cuối hoặc phần tử duy nhất chỉ bằng thao tác nối lại con trỏ và cập nhật `head`, `tail`, `_size`, không cần dịch chuyển dữ liệu. | `dict`/`set` để tra cứu nhanh O(1) (vi phạm ràng buộc C-03 và không phù hợp với cấu trúc hàng đợi tuyến tính của đề). |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) kết hợp hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `push`/`pop`/`clear` O(1); `dat_lich` O(n) (do kiểm tra trùng); `huy_lich` O(n); `hoan_tac`/`lam_lai` O(1) với đặt, O(n) với huỷ | Hoàn tác và làm lại có bản chất LIFO nên hai ngăn xếp là lựa chọn tự nhiên nhất; `list` cho phép chèn lại đúng `vi_tri` khi hoàn tác thao tác huỷ. | `LinkedQueue` cho lịch sử (sai thứ tự FIFO); lưu một biến thao tác đơn lẻ (không hỗ trợ hoàn tác/làm lại nhiều bước liên tiếp). |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` (`gan_day`) | `append` O(1), duyệt tối đa 5 phần tử O(1) | Giữ đúng thứ tự cũ trước mới sau và tự động loại xe cũ nhất khi vượt quá 5 xe mà không cần code cắt danh sách thủ công. | `list` (khi đầy phải `pop(0)` hoặc cắt lát tạo list mới mỗi lần thêm). |
| Tính tiền theo bậc (FR-08) | Danh sách bậc giá `[(số kWh bậc, đơn giá), ..., (None, đơn giá)]` kết hợp đệ quy | `tien_sac` O(k) số lời gọi đệ quy (k là số bậc giá; với bảng mặc định k = 3 là O(1)) | Đáp ứng đúng yêu cầu đệ quy FR-08, chia bài toán thành tiền ở bậc đầu cộng đệ quy cho phần kWh còn lại, chạy đúng với mọi bảng giá nhiều bậc. | Vòng lặp `for`/`while` (vi phạm yêu cầu FR-08); chuỗi `if/elif` cố định 3 bậc (không tổng quát được cho bảng giá tuỳ biến). |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Chỉ tạo một node mới, nối trực tiếp vào sau `tail` và tăng `_size` mà không cần duyệt hàng. |
| LinkedQueue.dequeue | O(1) | Chỉ lấy giá trị tại `head`, dời `head` sang node kế tiếp (đặt `tail = None` nếu rỗng) và giảm `_size`. |
| LinkedQueue.roi_hang | O(n) | Trường hợp xấu nhất (phần tử nằm ở cuối hoặc không có trong hàng) phải duyệt qua toàn bộ n node. |
| LichSac.huy_lich | O(n) | Phải duyệt tuyến tính để tìm vị trí biển số trong `ds_lich` và `pop(vi_tri)` dịch các phần tử phía sau. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Lấy thao tác từ `_lich_su` và đẩy sang `_lam_lai` tốn O(1), nhưng `ds_lich.insert(vi_tri, bien_so)` phải dịch tối đa n phần tử sang phải. |
| TramSac.xe_den | O(n) | Chuẩn hoá biển số và `enqueue` tốn O(1), nhưng bước kiểm tra biển số trùng phải duyệt qua toàn bộ xe đang ở hai hàng chờ. |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra rỗng, so sánh `_lien_tiep`, gọi `dequeue()` O(1) và thêm vào `gan_day` O(1). |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 27.2 | 2.4 | 0.5
40000 | 128.9 | 5.0 | 1.1
80000 | 568.5 | 13.6 | 5.0
```

Nhận xét: khi n gấp đôi, thời gian mỗi cột tăng khoảng mấy lần? Vì sao? Kết luận nên dùng cách nào cho VoltGo.

Khi `n` tăng gấp đôi (từ 20.000 lên 40.000 rồi 80.000), thời gian của `list.pop(0)` tăng khoảng 4,4 – 4,7 lần vì mỗi lệnh `pop(0)` phải dịch chuyển toàn bộ phần tử còn lại mất O(n), nên lấy hết `n` phần tử có độ phức tạp O(n²). Trong khi đó, cả `LinkedQueue.dequeue()` và `deque.popleft()` chỉ tăng xấp xỉ 2 – 2,7 lần (tăng tuyến tính) vì mỗi thao tác lấy đầu là O(1), tổng thời gian lấy hết là O(n). Ở cùng kích thước `n`, `collections.deque` nhanh hơn `LinkedQueue` khoảng 3 – 5 lần do được cài đặt trực tiếp bằng C theo khối bộ nhớ nên ít tốn chi phí cấp phát đối tượng Python cho từng `Node`. Kết luận: tuyệt đối không dùng `list.pop(0)` cho hàng đợi của VoltGo; trong bài học cần tuân thủ C-02 thì `LinkedQueue` đạt chuẩn O(1) và đủ nhanh, còn trong triển khai thực tế Python nên ưu tiên `collections.deque`.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt qua danh sách một lần, cộng dồn `phien["kwh"]`, không làm thay đổi danh sách đầu vào và trả về 0 khi danh sách rỗng. |
| ai_bo_phien_xong | Sai | O(n²) | Vừa duyệt `for phien in ds_phien` vừa gọi `ds_phien.remove(phien)` nên bỏ sót phần tử khi có hai phiên `"xong"` đứng liền nhau, đồng thời làm thay đổi trực tiếp `ds_phien` đầu vào; mỗi lần `remove` tốn O(n) khiến tổng thời gian thành O(n²). |
| ai_dem_luot | Đúng kết quả nhưng kém hiệu năng | O(n²) | Kết quả trả về đúng thứ tự xuất hiện đầu tiên và không sửa đầu vào, nhưng mỗi vòng lặp đều dựng lại list tạm `[cap[0] for cap in ket_qua]` và gọi `ds_bien_so.count(bs)` duyệt lại cả danh sách, nên với n phần tử khác nhau sẽ chạy O(n²). |

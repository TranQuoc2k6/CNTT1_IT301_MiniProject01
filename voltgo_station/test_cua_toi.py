"""Test tự viết (Phần 1, yêu cầu FR-04 trong SRS). Chạy: python -m pytest -q test_cua_toi.py
Viết ít nhất 6 hàm test cho ctdl.py và lich_sac.py, mỗi hàm tập trung vào một trường hợp biên.
Không dùng pytest.raises: kiểm tra ngoại lệ bằng try/except như hàm mẫu dưới đây.
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_mau_dequeue_hang_rong_bao_loi():
    # Hàm mẫu: được giữ lại và tính vào số test của bạn.
    q = LinkedQueue()
    try:
        q.dequeue()
    except IndexError as loi:
        assert str(loi) == "hàng đợi rỗng"
    else:
        assert False, "dequeue hàng rỗng phải báo IndexError"


# Viết thêm các hàm test_... của bạn bên dưới.


def test_queue_lay_het_roi_them_lai():
    # Trường hợp biên: lấy phần tử cuối cùng thì head = tail = None, sau đó thêm lại vẫn chạy đúng
    q = LinkedQueue()
    q.enqueue("51K-111.11")
    assert q.size() == 1
    assert q.dequeue() == "51K-111.11"
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None

    # Thêm lại phần tử mới sau khi hàng đã rỗng
    q.enqueue("51K-222.22")
    q.enqueue("51K-333.33")
    assert q.size() == 2
    assert q.peek() == "51K-222.22"
    assert q.to_list() == ["51K-222.22", "51K-333.33"]
    assert q.dequeue() == "51K-222.22"
    assert q.dequeue() == "51K-333.33"
    assert q.head is None and q.tail is None


def test_queue_roi_hang_rong_va_khong_ton_tai():
    # Trường hợp biên: rời hàng khi hàng rỗng hoặc biển số không tồn tại
    q = LinkedQueue()
    assert q.roi_hang("A") is False
    assert q.size() == 0
    assert q.head is None and q.tail is None

    q.enqueue("A")
    q.enqueue("B")
    assert q.roi_hang("Z") is False
    assert q.size() == 2
    assert q.to_list() == ["A", "B"]


def test_queue_roi_hang_mot_phan_tu():
    # Trường hợp biên: rời phần tử duy nhất trong hàng, sau đó thêm mới lại
    q = LinkedQueue()
    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None

    q.enqueue("B")
    q.enqueue("C")
    assert q.size() == 2
    assert q.to_list() == ["B", "C"]


def test_queue_roi_hang_dau_va_cuoi():
    # Trường hợp biên: rời phần tử đầu hàng và cuối hàng phải giữ đúng head, tail, _size
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)

    # Bỏ phần tử đầu
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C"]
    assert q.size() == 2
    assert q.peek() == "B"

    # Bỏ phần tử cuối rồi enqueue thêm để kiểm tra tail đã được cập nhật đúng
    assert q.roi_hang("C") is True
    assert q.to_list() == ["B"]
    assert q.size() == 1
    assert q.tail is not None and q.tail.value == "B"

    q.enqueue("D")
    assert q.to_list() == ["B", "D"]
    assert q.size() == 2
    assert q.tail.value == "D"


def test_queue_roi_hang_trung_lap_chi_bo_dau_tien():
    # Trường hợp biên: có giá trị lặp lại, roi_hang chỉ bỏ node đầu tiên tìm thấy
    q = LinkedQueue()
    for x in ["A", "B", "A"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "A"]
    assert q.size() == 2


def test_stack_rong_bao_loi_va_peek_khong_xoa():
    # Trường hợp biên: pop và peek trên ngăn xếp rỗng phải báo đúng IndexError
    s = LinkedStack()
    try:
        s.pop()
    except IndexError as loi:
        assert str(loi) == "ngăn xếp rỗng"
    else:
        assert False, "pop ngăn xếp rỗng phải báo IndexError"

    try:
        s.peek()
    except IndexError as loi:
        assert str(loi) == "ngăn xếp rỗng"
    else:
        assert False, "peek ngăn xếp rỗng phải báo IndexError"

    # peek không làm thay đổi đỉnh và kích thước
    s.push("X")
    assert s.peek() == "X"
    assert s.peek() == "X"
    assert s.size() == 1
    assert s.pop() == "X"
    assert s.is_empty() is True
    assert s.size() == 0


def test_stack_clear_va_them_lai():
    # Trường hợp biên: clear() xoá sạch dữ liệu và kích thước về 0, sau đó push lại bình thường
    s = LinkedStack()
    for x in [10, 20, 30]:
        s.push(x)
    s.clear()
    assert s.is_empty() is True
    assert s.head is None
    assert s.size() == 0

    try:
        s.pop()
    except IndexError as loi:
        assert str(loi) == "ngăn xếp rỗng"
    else:
        assert False, "pop sau clear phải báo IndexError"

    s.push(99)
    assert s.size() == 1
    assert s.peek() == 99
    assert s.pop() == 99


def test_lich_dat_trung_bao_loi_va_huy_khong_co():
    # Trường hợp biên: đặt trùng báo ValueError và không ghi lịch sử; huỷ xe không có trả False
    lich = LichSac()
    assert lich.huy_lich("51K-999.99") is False
    assert lich.hoan_tac() is None

    lich.dat_lich("51K-111.11")
    try:
        lich.dat_lich("51K-111.11")
    except ValueError as loi:
        assert str(loi) == "Xe đã có lịch sạc"
    else:
        assert False, "đặt trùng biển số phải báo ValueError"

    assert lich.ds_lich == ["51K-111.11"]
    assert lich.hoan_tac() == "51K-111.11"
    # Lần đặt trùng bị lỗi không được ghi vào lịch sử nên không còn gì để hoàn tác
    assert lich.hoan_tac() is None


def test_lich_hoan_tac_huy_dung_vi_tri():
    # Trường hợp biên: hoàn tác thao tác huỷ ở đầu, giữa, cuối phải khôi phục đúng vị trí cũ
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")

    # Huỷ ở giữa
    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Huỷ ở đầu
    assert lich.huy_lich("51K-111.11") is True
    assert lich.ds_lich == ["51K-222.22", "51K-333.33"]
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Huỷ ở cuối
    assert lich.huy_lich("51K-333.33") is True
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]


def test_lich_hoan_tac_va_lam_lai_nhieu_buoc():
    # Trường hợp biên: hoàn tác và làm lại nhiều thao tác liên tiếp (cả đặt và huỷ), đến khi rỗng trả None
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None

    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.huy_lich("51K-111.11") is True
    assert lich.ds_lich == ["51K-222.22"]

    # Hoàn tác toàn bộ 3 bước
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11"]
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == []
    assert lich.hoan_tac() is None

    # Làm lại toàn bộ 3 bước (bao gồm cả làm lại lệnh huỷ)
    assert lich.lam_lai() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11"]
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]
    assert lich.lam_lai() == "51K-111.11"
    assert lich.ds_lich == ["51K-222.22"]
    assert lich.lam_lai() is None


def test_lich_thao_tac_moi_xoa_lam_lai():
    # Trường hợp biên: thao tác mới thành công xoá _lam_lai; thao tác thất bại không xoá _lam_lai
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"

    # Thao tác thất bại (đặt trùng hoặc huỷ xe không có) KHÔNG được làm mất thao tác chờ làm lại
    try:
        lich.dat_lich("51K-111.11")
    except ValueError:
        pass
    assert lich.huy_lich("51K-999.99") is False
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]

    # Hoàn tác rồi đặt lịch mới thành công -> mất danh sách làm lại
    assert lich.hoan_tac() == "51K-222.22"
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Hoàn tác rồi huỷ lịch thành công -> cũng mất danh sách làm lại
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.huy_lich("51K-111.11") is True
    assert lich.lam_lai() is None
    assert lich.ds_lich == []

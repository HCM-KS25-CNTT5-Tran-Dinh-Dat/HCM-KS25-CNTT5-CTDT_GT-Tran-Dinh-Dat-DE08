"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("don_1")
    q.enqueue("don_2")
    q.enqueue("don_3")

    ket_qua = q.roi_hang("don_3")
    q.enqueue("don_4")

    assert ket_qua is True
    assert q.to_list() == ["don_1", "don_2", "don_4"]
    assert q.tail.value == "don_4"


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    q.enqueue("don_1")
    q.enqueue("don_2")

    ket_qua = q.roi_hang("don_1")

    assert ket_qua is True
    assert q.to_list() == ["don_2"]
    assert q.dequeue() == "don_2"
    assert q.is_empty() is True

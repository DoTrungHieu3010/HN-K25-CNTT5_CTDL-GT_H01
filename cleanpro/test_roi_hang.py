"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("D1")
    q.enqueue("D2")
    q.enqueue("D3")

    assert q.roi_hang("D3") is True
    q.enqueue("D4")

    assert q.dequeue() == "D1"
    assert q.dequeue() == "D2"
    assert q.dequeue() == "D4"


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    q.enqueue("D1")
    q.enqueue("D2")

    assert q.roi_hang("D1") is True
    assert q.dequeue() == "D2"
"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục glowhair: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_khach_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("KH-111")
    q.enqueue("KH-222")
    q.enqueue("KH-333")
    assert q.roi_hang("KH-333") == True
    q.enqueue("KH-444")
    assert q.to_list() == ["KH-111", "KH-222", "KH-444"]
    assert q.size() == 3


def test_roi_khach_dau_hang():
    q = LinkedQueue()
    q.enqueue("KH-111")
    q.enqueue("KH-222")
    assert q.roi_hang("KH-111") == True
    assert q.dequeue() == "KH-222"
    assert q.is_empty()

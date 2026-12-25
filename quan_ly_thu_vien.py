# Chuong trinh: Ung dung Quan ly Thu vien Thu nho (Console - Python)
# Hoc phan: Cau truc du lieu va giai thuat (FIT4004-D)

import sys
import time

# Dam bao in tieng Viet co dau khong bi loi tren Windows console
try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdin.reconfigure(encoding="utf-8")
except Exception:
    pass


# ============================================================
# 1. CAU TRUC DU LIEU SACH
# ============================================================
class Sach:
    def __init__(self, ma_sach, ten_sach, tac_gia, nam_xb, so_luong):
        self.ma_sach = ma_sach
        self.ten_sach = ten_sach
        self.tac_gia = tac_gia
        self.nam_xb = nam_xb
        self.so_luong = so_luong

    def copy(self):
        return Sach(self.ma_sach, self.ten_sach, self.tac_gia, self.nam_xb, self.so_luong)

    def __str__(self):
        return f"{self.ma_sach:<6} | {self.ten_sach:<34} | {self.tac_gia:<22} | {self.nam_xb:<6} | {self.so_luong:<4}"


# ============================================================
# 2. DANH SACH LIEN KET DON (QUAN LY SACH)
# ============================================================
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class DanhSachSach:
    def __init__(self):
        self.head = None
        self.size = 0

    # Them sach vao cuoi danh sach lien ket
    def them_sach(self, sach):
        node_moi = Node(sach)
        if self.head is None:
            self.head = node_moi
        else:
            p = self.head
            while p.next is not None:
                p = p.next
            p.next = node_moi
        self.size += 1

    # Tim node theo ma sach
    def tim_theo_ma(self, ma_sach):
        p = self.head
        while p is not None:
            if p.data.ma_sach == ma_sach:
                return p.data
            p = p.next
        return None

    # Xoa sach theo ma, tra ve True neu xoa duoc
    def xoa_theo_ma(self, ma_sach):
        p = self.head
        truoc = None
        while p is not None:
            if p.data.ma_sach == ma_sach:
                if truoc is None:
                    self.head = p.next
                else:
                    truoc.next = p.next
                self.size -= 1
                return True
            truoc = p
            p = p.next
        return False

    # Tim kiem theo ten sach hoac ten tac gia (khong phan biet hoa thuong)
    def tim_theo_ten_hoac_tac_gia(self, tu_khoa):
        ket_qua = []
        key = tu_khoa.strip().lower()
        p = self.head
        while p is not None:
            if key in p.data.ten_sach.lower() or key in p.data.tac_gia.lower():
                ket_qua.append(p.data)
            p = p.next
        return ket_qua

    # Chuyen danh sach lien ket sang mang (list) de phuc vu sap xep
    def sang_mang(self):
        ds = []
        p = self.head
        while p is not None:
            ds.append(p.data.copy())
            p = p.next
        return ds

    def hien_thi(self):
        if self.head is None:
            print("  (Danh sach sach hien dang trong)")
            return
        in_tieu_de_bang()
        p = self.head
        while p is not None:
            print(p.data)
            p = p.next
        print("-" * 86)
        print(f"Tong so dau sach: {self.size}")


# ============================================================
# 3. QUEUE - HANG DOI QUAN LY MUON SACH (FIFO)
# ============================================================
class YeuCauMuon:
    def __init__(self, ten_nguoi_muon, ma_sach):
        self.ten_nguoi_muon = ten_nguoi_muon
        self.ma_sach = ma_sach


class NodeQueue:
    def __init__(self, data):
        self.data = data
        self.next = None


class HangDoiMuon:
    def __init__(self):
        self.front = None
        self.rear = None
        self.count = 0

    def is_empty(self):
        return self.front is None

    # Them nguoi muon vao cuoi hang doi
    def enqueue(self, ten_nguoi_muon, ma_sach):
        yc = YeuCauMuon(ten_nguoi_muon, ma_sach)
        node_moi = NodeQueue(yc)
        if self.rear is None:
            self.front = self.rear = node_moi
        else:
            self.rear.next = node_moi
            self.rear = node_moi
        self.count += 1

    # Lay nguoi muon o dau hang doi ra xu ly (FIFO)
    def dequeue(self):
        if self.is_empty():
            return None
        yc = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self.count -= 1
        return yc

    def hien_thi(self):
        if self.is_empty():
            print("  (Chua co ai trong hang doi muon sach)")
            return
        print("\n--- HANG DOI MUON SACH (FIFO - Vao truoc ra truoc) ---")
        p = self.front
        stt = 1
        while p is not None:
            print(f"  {stt}. Nguoi muon: {p.data.ten_nguoi_muon} | Ma sach: {p.data.ma_sach}")
            p = p.next
            stt += 1


# ============================================================
# 4. STACK - NGAN XEP QUAN LY LICH SU TRA SACH (LIFO)
# ============================================================
class BanGhiTra:
    def __init__(self, ten_nguoi_tra, ma_sach, thoi_gian):
        self.ten_nguoi_tra = ten_nguoi_tra
        self.ma_sach = ma_sach
        self.thoi_gian = thoi_gian


class NodeStack:
    def __init__(self, data):
        self.data = data
        self.next = None


class NganXepTra:
    def __init__(self):
        self.top = None
        self.count = 0

    def is_empty(self):
        return self.top is None

    # Day ban ghi tra sach len dinh stack
    def push(self, ten_nguoi_tra, ma_sach):
        thoi_gian = time.strftime("%H:%M:%S %d/%m/%Y")
        bg = BanGhiTra(ten_nguoi_tra, ma_sach, thoi_gian)
        node_moi = NodeStack(bg)
        node_moi.next = self.top
        self.top = node_moi
        self.count += 1

    # Lay ban ghi tra sach gan nhat (LIFO)
    def pop(self):
        if self.is_empty():
            return None
        bg = self.top.data
        self.top = self.top.next
        self.count -= 1
        return bg

    def hien_thi(self):
        if self.is_empty():
            print("  (Chua co lich su tra sach)")
            return
        print("\n--- LICH SU TRA SACH (LIFO - Gan nhat o tren cung) ---")
        p = self.top
        stt = 1
        while p is not None:
            print(f"  {stt}. Nguoi tra: {p.data.ten_nguoi_tra} | Ma sach: {p.data.ma_sach} | Luc: {p.data.thoi_gian}")
            p = p.next
            stt += 1


# ============================================================
# 5. CAY NHI PHAN TIM KIEM (BST) - QUAN LY DANH MUC THEO MA
# ============================================================
class NodeCay:
    def __init__(self, sach):
        self.data = sach
        self.left = None
        self.right = None


class CayBST:
    def __init__(self):
        self.root = None

    def them(self, sach):
        self.root = self._them_de_quy(self.root, sach)

    def _them_de_quy(self, node, sach):
        if node is None:
            return NodeCay(sach)
        if sach.ma_sach < node.data.ma_sach:
            node.left = self._them_de_quy(node.left, sach)
        elif sach.ma_sach > node.data.ma_sach:
            node.right = self._them_de_quy(node.right, sach)
        else:
            # Neu trung ma thi cap nhat thong tin
            node.data = sach
        return node

    # Tim kiem theo ma sach, tra ve (sach, so_buoc)
    def tim_theo_ma(self, ma_sach):
        p = self.root
        buoc = 0
        while p is not None:
            buoc += 1
            if ma_sach == p.data.ma_sach:
                return p.data, buoc
            elif ma_sach < p.data.ma_sach:
                p = p.left
            else:
                p = p.right
        return None, buoc

    # Xoa node khoi BST de dong bo voi danh sach lien ket
    def xoa_theo_ma(self, ma_sach):
        self.root = self._xoa_de_quy(self.root, ma_sach)

    def _tim_nho_nhat(self, node):
        cur = node
        while cur.left is not None:
            cur = cur.left
        return cur

    def _xoa_de_quy(self, node, ma_sach):
        if node is None:
            return None
        if ma_sach < node.data.ma_sach:
            node.left = self._xoa_de_quy(node.left, ma_sach)
        elif ma_sach > node.data.ma_sach:
            node.right = self._xoa_de_quy(node.right, ma_sach)
        else:
            # Truong hop 0 hoac 1 con
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            # Truong hop 2 con: lay node nho nhat ben cay con phai thay the
            ke_vi = self._tim_nho_nhat(node.right)
            node.data = ke_vi.data
            node.right = self._xoa_de_quy(node.right, ke_vi.data.ma_sach)
        return node

    # Duyet trung thu tu (LNR) -> Ma sach tang dan
    def duyet_inorder(self):
        ket_qua = []
        self._inorder(self.root, ket_qua)
        return ket_qua

    def _inorder(self, node, kq):
        if node is not None:
            self._inorder(node.left, kq)
            kq.append(node.data)
            self._inorder(node.right, kq)

    # Duyet tien thu tu (NLR)
    def duyet_preorder(self):
        ket_qua = []
        self._preorder(self.root, ket_qua)
        return ket_qua

    def _preorder(self, node, kq):
        if node is not None:
            kq.append(node.data)
            self._preorder(node.left, kq)
            self._preorder(node.right, kq)

    # Duyet hau thu tu (LRN)
    def duyet_postorder(self):
        ket_qua = []
        self._postorder(self.root, ket_qua)
        return ket_qua

    def _postorder(self, node, kq):
        if node is not None:
            self._postorder(node.left, kq)
            self._postorder(node.right, kq)
            kq.append(node.data)


# ============================================================
# 6. CAC THUAT TOAN SAP XEP (BUBBLE, SELECTION, INSERTION, MERGE)
# ============================================================
def lay_khoa_sap_xep(sach, tieu_chi):
    if tieu_chi == "nam":
        return sach.nam_xb
    return sach.ten_sach.lower()


def bubble_sort(arr, tieu_chi):
    a = [s.copy() for s in arr]
    n = len(a)
    so_sanh = 0
    gan = 0
    for i in range(n - 1):
        co_doi_cho = False
        for j in range(n - i - 1):
            so_sanh += 1
            if lay_khoa_sap_xep(a[j], tieu_chi) > lay_khoa_sap_xep(a[j + 1], tieu_chi):
                tam = a[j]
                a[j] = a[j + 1]
                a[j + 1] = tam
                gan += 3
                co_doi_cho = True
        if not co_doi_cho:
            break
    return a, so_sanh, gan


def selection_sort(arr, tieu_chi):
    a = [s.copy() for s in arr]
    n = len(a)
    so_sanh = 0
    gan = 0
    for i in range(n - 1):
        vi_tri_min = i
        for j in range(i + 1, n):
            so_sanh += 1
            if lay_khoa_sap_xep(a[j], tieu_chi) < lay_khoa_sap_xep(a[vi_tri_min], tieu_chi):
                vi_tri_min = j
        if vi_tri_min != i:
            tam = a[i]
            a[i] = a[vi_tri_min]
            a[vi_tri_min] = tam
            gan += 3
    return a, so_sanh, gan


def insertion_sort(arr, tieu_chi):
    a = [s.copy() for s in arr]
    n = len(a)
    so_sanh = 0
    gan = 0
    for i in range(1, n):
        key_sach = a[i]
        gan += 1
        j = i - 1
        while j >= 0:
            so_sanh += 1
            if lay_khoa_sap_xep(a[j], tieu_chi) > lay_khoa_sap_xep(key_sach, tieu_chi):
                a[j + 1] = a[j]
                gan += 1
                j -= 1
            else:
                break
        a[j + 1] = key_sach
        gan += 1
    return a, so_sanh, gan


# Thuat toan tu de xuat: Merge Sort - do phuc tap O(n log n) on dinh
def merge_sort(arr, tieu_chi):
    a = [s.copy() for s in arr]
    dem = {"so_sanh": 0, "gan": 0}

    def tron(ds, left, mid, right):
        L = ds[left : mid + 1]
        R = ds[mid + 1 : right + 1]
        dem["gan"] += len(L) + len(R)

        i = j = 0
        k = left
        while i < len(L) and j < len(R):
            dem["so_sanh"] += 1
            if lay_khoa_sap_xep(L[i], tieu_chi) <= lay_khoa_sap_xep(R[j], tieu_chi):
                ds[k] = L[i]
                i += 1
            else:
                ds[k] = R[j]
                j += 1
            dem["gan"] += 1
            k += 1

        while i < len(L):
            ds[k] = L[i]
            dem["gan"] += 1
            i += 1
            k += 1

        while j < len(R):
            ds[k] = R[j]
            dem["gan"] += 1
            j += 1
            k += 1

    def chia_de_tri(ds, left, right):
        if left < right:
            mid = (left + right) // 2
            chia_de_tri(ds, left, mid)
            chia_de_tri(ds, mid + 1, right)
            tron(ds, left, mid, right)

    if len(a) > 1:
        chia_de_tri(a, 0, len(a) - 1)
    return a, dem["so_sanh"], dem["gan"]


# ============================================================
# 7. HAM HO TRO NHAP XUAT VA CHUC NANG MENU
# ============================================================
def in_tieu_de_bang():
    print("-" * 86)
    print(f"{'Ma':<6} | {'Ten sach':<34} | {'Tac gia':<22} | {'Nam XB':<6} | {'SL':<4}")
    print("-" * 86)


def nhap_so_nguyen(thong_bao):
    while True:
        try:
            return int(input(thong_bao).strip())
        except ValueError:
            print("  -> Vui long nhap mot so nguyen hop le!")


def nap_du_lieu_mau(ds_sach, cay_bst):
    du_lieu = [
        Sach(105, "Cau truc du lieu va giai thuat", "Do Xuan Loi", 2021, 5),
        Sach(102, "Lap trinh Python co ban", "Nguyen Van An", 2023, 8),
        Sach(108, "Kien truc va he dieu hanh", "Le Van Phong", 2020, 4),
        Sach(101, "Co so du lieu quan he", "Tran Thi Minh", 2019, 6),
        Sach(106, "Mang may tinh can ban", "Pham Quang Huy", 2022, 3),
        Sach(104, "Toan roi rac ung dung", "Nguyen Duc Nghia", 2018, 7),
        Sach(107, "Nhap mon tri tue nhan tao", "Vu Hoang Nam", 2024, 5),
        Sach(103, "Kinh te chinh tri Mac - Lenin", "Bo GD va DT", 2021, 10),
    ]
    dem_them = 0
    for s in du_lieu:
        if ds_sach.tim_theo_ma(s.ma_sach) is None:
            ds_sach.them_sach(s)
            cay_bst.them(s)
            dem_them += 1
    return dem_them


def menu_quan_ly_sach(ds_sach, cay_bst):
    while True:
        print("\n--- QUAN LY SACH (DANH SACH LIEN KET) ---")
        print("1. Them sach moi")
        print("2. Xoa sach theo ma")
        print("3. Tim kiem sach theo ten hoac tac gia")
        print("4. Hien thi toan bo danh sach")
        print("0. Quay lai menu chinh")
        chon = input("Chon chuc nang: ").strip()

        if chon == "1":
            ma = nhap_so_nguyen("  Nhap ma sach (so nguyen): ")
            if ds_sach.tim_theo_ma(ma) is not None:
                print(f"  -> Ma sach {ma} da ton tai, vui long nhap ma khac!")
                continue
            ten = input("  Nhap ten sach: ").strip()
            tac_gia = input("  Nhap ten tac gia: ").strip()
            nam = nhap_so_nguyen("  Nhap nam xuat ban: ")
            sl = nhap_so_nguyen("  Nhap so luong: ")
            if sl < 0:
                print("  -> So luong khong duoc am!")
                continue
            sach_moi = Sach(ma, ten, tac_gia, nam, sl)
            ds_sach.them_sach(sach_moi)
            cay_bst.them(sach_moi)
            print(f"  -> Da them sach '{ten}' (Ma: {ma}) vao danh sach va cay BST.")

        elif chon == "2":
            ma = nhap_so_nguyen("  Nhap ma sach can xoa: ")
            if ds_sach.xoa_theo_ma(ma):
                cay_bst.xoa_theo_ma(ma)
                print(f"  -> Da xoa sach co ma {ma} khoi he thong.")
            else:
                print(f"  -> Khong tim thay sach co ma {ma}.")

        elif chon == "3":
            tu_khoa = input("  Nhap tu khoa (ten sach hoac tac gia): ").strip()
            kq = ds_sach.tim_theo_ten_hoac_tac_gia(tu_khoa)
            if not kq:
                print(f"  -> Khong tim thay sach nao khop voi '{tu_khoa}'.")
            else:
                print(f"\nKet qua tim kiem cho '{tu_khoa}' ({len(kq)} sach):")
                in_tieu_de_bang()
                for s in kq:
                    print(s)
                print("-" * 86)

        elif chon == "4":
            print("\nDANH SACH TOAN BO SACH TRONG THU VIEN:")
            ds_sach.hien_thi()

        elif chon == "0":
            break
        else:
            print("  -> Lua chon khong hop le.")


def menu_muon_sach(ds_sach, hang_doi):
    while True:
        print("\n--- QUAN LY MUON SACH (QUEUE - FIFO) ---")
        print("1. Them nguoi vao hang doi muon sach (Enqueue)")
        print("2. Xu ly muon sach cho nguoi dau hang doi (Dequeue)")
        print("3. Xem danh sach hang doi hien tai")
        print("0. Quay lai menu chinh")
        chon = input("Chon chuc nang: ").strip()

        if chon == "1":
            ten = input("  Nhap ten nguoi muon: ").strip()
            ma = nhap_so_nguyen("  Nhap ma sach muon muon: ")
            hang_doi.enqueue(ten, ma)
            print(f"  -> Da them '{ten}' (muon sach ma {ma}) vao cuoi hang doi.")

        elif chon == "2":
            yc = hang_doi.dequeue()
            if yc is None:
                print("  -> Hang doi dang rong, khong co yeu cau nao.")
                continue
            sach = ds_sach.tim_theo_ma(yc.ma_sach)
            if sach is None:
                print(f"  -> Nguoi muon '{yc.ten_nguoi_muon}': khong tim thay sach ma {yc.ma_sach}.")
            elif sach.so_luong <= 0:
                print(f"  -> Nguoi muon '{yc.ten_nguoi_muon}': sach '{sach.ten_sach}' hien da het!")
            else:
                sach.so_luong -= 1
                print(f"  -> Cho '{yc.ten_nguoi_muon}' muon thanh cong sach '{sach.ten_sach}' (Ma {sach.ma_sach}).")
                print(f"     So luong con lai trong kho: {sach.so_luong}")

        elif chon == "3":
            hang_doi.hien_thi()

        elif chon == "0":
            break
        else:
            print("  -> Lua chon khong hop le.")


def menu_tra_sach(ds_sach, ngan_xep):
    while True:
        print("\n--- QUAN LY TRA SACH (STACK - LIFO) ---")
        print("1. Ghi nhan tra sach (Push vao lich su & cong lai so luong)")
        print("2. Lay thong tin lan tra sach gan nhat (Pop)")
        print("3. Xem toan bo lich su tra sach")
        print("0. Quay lai menu chinh")
        chon = input("Chon chuc nang: ").strip()

        if chon == "1":
            ten = input("  Nhap ten nguoi tra: ").strip()
            ma = nhap_so_nguyen("  Nhap ma sach tra: ")
            sach = ds_sach.tim_theo_ma(ma)
            if sach is None:
                print(f"  -> Khong tim thay sach ma {ma} trong thu vien!")
            else:
                sach.so_luong += 1
                ngan_xep.push(ten, ma)
                print(f"  -> Da nhan tra sach '{sach.ten_sach}' tu '{ten}'. So luong hien tai: {sach.so_luong}")

        elif chon == "2":
            bg = ngan_xep.pop()
            if bg is None:
                print("  -> Lich su tra sach dang rong.")
            else:
                print(f"  -> Ban ghi tra gan nhat (Pop): {bg.ten_nguoi_tra} | Ma sach: {bg.ma_sach} | Luc: {bg.thoi_gian}")

        elif chon == "3":
            ngan_xep.hien_thi()

        elif chon == "0":
            break
        else:
            print("  -> Lua chon khong hop le.")


def menu_cay_bst(cay_bst):
    while True:
        print("\n--- QUAN LY DANH MUC BANG CAY BST ---")
        print("1. Tim kiem sach theo ma tren BST")
        print("2. Duyet Inorder (LNR - hien thi theo ma sach tang dan)")
        print("3. Duyet Preorder (NLR)")
        print("4. Duyet Postorder (LRN)")
        print("0. Quay lai menu chinh")
        chon = input("Chon chuc nang: ").strip()

        if chon == "1":
            ma = nhap_so_nguyen("  Nhap ma sach can tim: ")
            sach, buoc = cay_bst.tim_theo_ma(ma)
            if sach is not None:
                print(f"  -> Tim thay sau {buoc} buoc so sanh tren BST:")
                in_tieu_de_bang()
                print(sach)
                print("-" * 86)
            else:
                print(f"  -> Khong tim thay sach ma {ma} (da duyet {buoc} nut).")

        elif chon in ("2", "3", "4"):
            if chon == "2":
                ds = cay_bst.duyet_inorder()
                ten_duyet = "INORDER (LNR - Ma tang dan)"
            elif chon == "3":
                ds = cay_bst.duyet_preorder()
                ten_duyet = "PREORDER (NLR)"
            else:
                ds = cay_bst.duyet_postorder()
                ten_duyet = "POSTORDER (LRN)"

            if not ds:
                print("  -> Cay BST dang rong.")
            else:
                print(f"\nDANH MUC SACH - DUYET {ten_duyet}:")
                in_tieu_de_bang()
                for s in ds:
                    print(s)
                print("-" * 86)

        elif chon == "0":
            break
        else:
            print("  -> Lua chon khong hop le.")


def menu_sap_xep(ds_sach):
    arr = ds_sach.sang_mang()
    if len(arr) == 0:
        print("  -> Thu vien dang trong, chua co sach de sap xep.")
        return

    print("\n--- SAP XEP SACH & SO SANH HIEU NANG ---")
    print("Chon tieu chi sap xep:")
    print("  1. Theo ten sach (A -> Z)")
    print("  2. Theo nam xuat ban (tang dan)")
    c_tc = input("Chon tieu chi (1/2): ").strip()
    tieu_chi = "nam" if c_tc == "2" else "ten"
    ten_tc = "Nam xuat ban" if tieu_chi == "nam" else "Ten sach"

    print("\nChon thuat toan sap xep:")
    print("  1. Bubble Sort")
    print("  2. Selection Sort")
    print("  3. Insertion Sort")
    print("  4. Merge Sort (thuat toan tu de xuat)")
    print("  5. Chay so sanh ca 4 thuat toan")
    c_tt = input("Chon thuat toan (1-5): ").strip()

    cac_thuat_toan = [
        ("Bubble Sort", bubble_sort),
        ("Selection Sort", selection_sort),
        ("Insertion Sort", insertion_sort),
        ("Merge Sort", merge_sort),
    ]

    if c_tt in ("1", "2", "3", "4"):
        ten_tt, ham = cac_thuat_toan[int(c_tt) - 1]
        t0 = time.perf_counter()
        kq, ss, g = ham(arr, tieu_chi)
        dt_ms = (time.perf_counter() - t0) * 1000
        print(f"\nKet qua sap xep theo [{ten_tc}] bang {ten_tt}:")
        in_tieu_de_bang()
        for s in kq:
            print(s)
        print("-" * 86)
        print(f"Thong ke: So phep so sanh = {ss} | So phep gan = {g} | Thoi gian = {dt_ms:.4f} ms")

    elif c_tt == "5":
        print(f"\nBANG SO SANH 4 THUAT TOAN (n = {len(arr)} sach, tieu chi: {ten_tc}):")
        print("-" * 68)
        print(f"{'Thuat toan':<18} | {'So phep so sanh':<16} | {'So phep gan':<14} | {'Thoi gian (ms)':<12}")
        print("-" * 68)
        kq_cuoi = None
        for ten_tt, ham in cac_thuat_toan:
            t0 = time.perf_counter()
            kq, ss, g = ham(arr, tieu_chi)
            dt_ms = (time.perf_counter() - t0) * 1000
            kq_cuoi = kq
            print(f"{ten_tt:<18} | {ss:<16} | {g:<14} | {dt_ms:<12.4f}")
        print("-" * 68)
        print(f"\nDanh sach sau khi sap xep theo [{ten_tc}]:")
        in_tieu_de_bang()
        for s in kq_cuoi:
            print(s)
        print("-" * 86)
    else:
        print("  -> Lua chon khong hop le.")


# ============================================================
# 8. CHUONG TRINH CHINH
# ============================================================
def main():
    ds_sach = DanhSachSach()
    cay_bst = CayBST()
    hang_doi_muon = HangDoiMuon()
    ngan_xep_tra = NganXepTra()

    # Nap san 8 cuon sach mau de tien kiem thu ngay khi chay
    so_nap = nap_du_lieu_mau(ds_sach, cay_bst)
    print(f"Khoi tao he thong thanh cong (da nap san {so_nap} dau sach mau).")

    while True:
        print("\n==========================================")
        print("   UNG DUNG QUAN LY THU VIEN THU NHO")
        print("==========================================")
        print("1. Quan ly sach (Them, Xoa, Tim, Hien thi)")
        print("2. Quan ly muon sach (Queue - FIFO)")
        print("3. Quan ly tra sach (Stack - LIFO)")
        print("4. Quan ly danh muc bang Cay BST")
        print("5. Sap xep sach (Bubble, Selection, Insertion, Merge)")
        print("0. Thoat chuong trinh")
        print("==========================================")
        chon = input("Nhap lua chon cua ban (0-5): ").strip()

        if chon == "1":
            menu_quan_ly_sach(ds_sach, cay_bst)
        elif chon == "2":
            menu_muon_sach(ds_sach, hang_doi_muon)
        elif chon == "3":
            menu_tra_sach(ds_sach, ngan_xep_tra)
        elif chon == "4":
            menu_cay_bst(cay_bst)
        elif chon == "5":
            menu_sap_xep(ds_sach)
        elif chon == "0":
            print("Da thoat chuong trinh. Cam on da su dung!")
            break
        else:
            print("Lua chon khong hop le, vui long chon tu 0 den 5!")


if __name__ == "__main__":
    main()

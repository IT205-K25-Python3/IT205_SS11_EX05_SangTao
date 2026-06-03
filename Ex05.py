'''
1. INPUT/OUTPUT:
   - Input:
     + Lua chon menu (1-6) tu ban phim.
     + Ma san pham, so luong, phan tram giam gia tu ban phim.
   - Output:
     + Menu 6 chuc nang.
     + Danh sach san pham voi thong tin giam gia va trang thai.
     + Thong tin thanh tien, tien hoan lai, thong bao loi.

2. DE XUAT GIAI PHAP:
   - Cau truc du lieu: List cac dict. Moi dict co them key "discount" (phan tram giam gia).
   - Cong thuc tinh:
     + Gia sau giam = Gia ban * (100 - discount) / 100.
     + Tien hoan lai = Gia sau giam * so luong tra.
   - Xu ly du lieu dau vao:
     + .strip().upper() cho ma san pham.
     + try-except cho so nguyen (so luong, giam gia).
     + Kiem tra phan tram giam gia nam trong [0, 70].
   - Xu ly logic:
     + Ban hang: Kiem tra ton kho > so luong can ban.
     + Doi tra: Kiem tra so luong tra <= so luong da ban. Tang quantity, tang returned, giam sold.
     + Giam gia: Cap nhat key "discount".
     +Nhap hang: Tang quantity.

3. THUAT TOAN (PSEUDOCODE):
   - Khoi tao product_list voi 3 san pham (co them key "discount" = 0).
   - While True:
     + Hien thi menu 6 chuc nang.
     + Nhap lua chon.
     + Neu 1 (Hien thi): Lap qua list, hien thi "Gia", "Giam gia", "Trang thai" (Co logic <=5, =0).
     + Neu 2 (Ban hang):
       * Nhap ma, so luong.
       * Kiem tra ma ton tai? (Neu khong -> Loi).
       * Kiem tra so luong hop le (>0)?
       * Kiem tra so luong <= quantity? (Neu > -> Loi).
       * Tinh thanh tien (co giam gia).
       * Tru quantity, tang sold.
     + Neu 3 (Doi tra):
       * Nhap ma, so luong.
       * Kiem tra ma ton tai?
       * Kiem tra so luong hop le?
       * Kiem tra so luong <= sold? (Neu > -> Loi).
       * Tang quantity, tang returned, giam sold.
       * Tinh tien hoan lai.
     + Neu 4 (Giam gia):
       * Nhap ma, phan tram.
       * Kiem tra ma ton tai?
       * Kiem tra phan tram [0, 70]? (Neu ngoai -> Loi).
       * Cap nhat discount.
     + Neu 5 (Nhap hang):
       * Nhap ma, so luong.
       * Kiem tra ma ton tai?
       * Kiem tra so luong hop le?
       * Tang quantity.
     + Neu 6 (Thoat): Break.
     + Khac: Loi, hien thi menu lai.
'''

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Ao polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quan kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Vay cong so nu",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

def hien_thi_menu():
    print("\n===== HE THONG QUAN LY GIAO DICH CỬA HÀNG YODY =====")
    print("1. Hien thi danh sach san pham")
    print("2. Ban san pham cho khach hang")
    print("3. Xu ly doi tra san pham")
    print("4. Ap dung giam gia cho san pham")
    print("5. Nhap them hang vao kho")
    print("6. Thoat chuong trinh")
    print("====================================================")

def hien_thi_danh_sach():
    print("\nDanh sach san pham hien tai:")
    if not product_list:
        print("Danh sach san pham hien dang trong.")
        return

    for index, p in enumerate(product_list, start=1):
        # Xac dinh trang thai
        if p["quantity"] == 0:
            trang_thai = "Het hang"
        elif p["quantity"] <= 5:
            trang_thai = "Sap het hang"
        else:
            trang_thai = "Con hang"
        
        # Hien thi theo dinh dang yeu cau
        print(f"{index}. Ma SP: {p['product_id']} | Ten: {p['product_name']} | Gia: {p['price']} | Tồn kho: {p['quantity']} | Đã bán: {p['sold']} | Đổi trả: {p['returned']} | Giảm giá: {p['discount']}% | Trạng thái: {trang_thai}")

def tim_kiem_san_pham(ma_input):
    """Ham trung gian tim san pham theo ma, tra ve dict hoac None."""
    for p in product_list:
        if p["product_id"] == ma_input:
            return p
    return None

def ban_san_pham():
    print("\n--- Ban san pham cho khach hang ---")
    ma_input = input("Nhap ma san pham khach muon mua: ").strip().upper()
    
    san_pham = tim_kiem_san_pham(ma_input)
    if not san_pham:
        print("Khong tim thay san pham can ban!")
        return

    try:
        so_luong = int(input("Nhap so luong khach mua: "))
        if so_luong <= 0:
            print("So luong mua khong hop le")
            return
    except ValueError:
        print("So luong mua khong hop le")
        return

    # Bẫy 3: Bán vượt quá tồn kho
    if so_luong > san_pham["quantity"]:
        print("So luong trong kho khong du de ban")
        return

    # Tinh tien
    gia_dong = san_pham["price"]
    discount = san_pham["discount"]
    gia_sau_giam = gia_dong * (100 - discount) / 100
    thanh_tien = gia_sau_giam * so_luong

    # Cap nhat du lieu
    san_pham["quantity"] -= so_luong
    san_pham["sold"] += so_luong

    print(f"Ban thanh cong! Tong tien khach phai tra: {thanh_tien:,.0f} dong")

def xu_ly_doi_tra():
    print("\n--- Xu ly doi tra san pham ---")
    ma_input = input("Nhap ma san pham khach muon doi/tra: ").strip().upper()

    san_pham = tim_kiem_san_pham(ma_input)
    if not san_pham:
        print("Khong tim thay san pham can doi tra!")
        return

    try:
        so_luong = int(input("Nhap so luong doi tra: "))
        if so_luong <= 0:
            print("So luong doi tra khong hop le")
            return
    except ValueError:
        print("So luong doi tra khong hop le")
        return

    # Bẫy 5: Số lượng đổi/trả vượt quá số lượng đã bán
    if so_luong > san_pham["sold"]:
        print("So luong doi tra khong duoc vuoat qua so luong da ban")
        return

    # Tinh tien hoan lai (theo gia hien tai sau giam gia)
    gia_dong = san_pham["price"]
    discount = san_pham["discount"]
    gia_sau_giam = gia_dong * (100 - discount) / 100
    tien_hoan_lai = gia_sau_giam * so_luong

    # Cap nhat du lieu
    san_pham["quantity"] += so_luong
    san_pham["sold"] -= so_luong
    san_pham["returned"] += so_luong

    print(f"Doi tra thanh cong! Tien hoan lai: {tien_hoan_lai:,.0f} dong")

def ap_dung_giam_gia():
    print("\n--- Ap dung giam gia ---")
    ma_input = input("Nhap ma san pham can ap dung giam gia: ").strip().upper()

    san_pham = tim_kiem_san_pham(ma_input)
    if not san_pham:
        print("Khong tim thay san pham can giam gia!")
        return

    try:
        phan_tram = int(input("Nhap phan tram giam gia: "))
        # Bẫy 6: Phần trăm giảm giá không hợp lệ (ngoài 0-70)
        if phan_tram < 0 or phan_tram > 70:
            print("Phan tram giam gia khong hop le (chi duoc tu 0 den 70)")
            return
    except ValueError:
        print("Phan tram giam gia khong hop le")
        return

    san_pham["discount"] = phan_tram
    print(f"Da ap dung giam gia {phan_tram}% cho san pham {san_pham['product_name']}")

def nhap_hang():
    print("\n--- Nhap them hang vao kho ---")
    ma_input = input("Nhap ma san pham can nhap them: ").strip().upper()

    san_pham = tim_kiem_san_pham(ma_input)
    if not san_pham:
        print("Khong tim thay san pham can nhap kho!")
        return

    try:
        so_luong = int(input("Nhap so luong nhap them: "))
        if so_luong <= 0:
            print("So luong nhap kho khong hop le")
            return
    except ValueError:
        print("So luong nhap kho khong hop le")
        return

    san_pham["quantity"] += so_luong
    print("Nhap hang thanh cong!")

def main():
    while True:
        hien_thi_menu()
        lua_chon = input("Ban chon: ")

        if lua_chon == '1':
            hien_thi_danh_sach()
        elif lua_chon == '2':
            ban_san_pham()
        elif lua_chon == '3':
            xu_ly_doi_tra()
        elif lua_chon == '4':
            ap_dung_giam_gia()
        elif lua_chon == '5':
            nhap_hang()
        elif lua_chon == '6':
            print("Thoat chuong trinh.")
            break
        else:
            print("Lua chon khong hop le, vui long nhap lai!")

if __name__ == "__main__":
    main()
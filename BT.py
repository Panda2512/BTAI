def ve_que(suc_khoe, so_ngay_nghi, quang_duong, tai_chinh, phuong_tien, nho_nha):

    ly_do = []

    if suc_khoe == "khong tot": # suc khoe khong tot thi khong nen ve
        ly_do.append("Khong nen ve que vi suc khoe ban khong tot.")


    if so_ngay_nghi <= 2 and quang_duong == "xa": # neu co 1 trong 2 dieu kien thi van co the can nhac ve
        ly_do.append("Khong nen ve que vi thoi gian nghi qua ngan va duong xa.")

    if tai_chinh == "khong" or phuong_tien == "khong":  # neu co 1 trong 2 dieu kien thi van co the can nhac ve
        ly_do.append("Khong nen ve que vi thieu tai chinh hoac phuong tien.")


    if suc_khoe == "tot" and so_ngay_nghi >= 3 and quang_duong in ["gan", "trung binh"] and tai_chinh == "co" and phuong_tien == "co" and nho_nha == "co":
        ly_do.append("Ban nen ve que nghi ngoi va tham gia dinh")

    if len(ly_do) == 0:
        ly_do.append("Tuy co it kho khan nhung ban nen ve que nghi ngoi cung gia dinh")

    return ly_do


print("=== DIP LE 2/9 CO NEN VE QUE KHONG? ===")


so_ngay_nghi = int(input("Ban duoc nghi bao nhieu ngay? (Nhap so nguyen): "))
quang_duong = input("Quang duong ve que? (gan / trung binh / xa): ").strip().lower()
tai_chinh = input("Ban co du tai chinh de di lai khong? (co / khong): ").strip().lower()
suc_khoe = input("Suc khoe cua ban hien tai? (tot / khong tot): ").strip().lower()
phuong_tien = input("Ban co phuong tien de ve khong? (co / khong): ").strip().lower()
nho_nha = input("Ban co muon ve tham moi nguoi khong? (co / khong): ").strip().lower()


ket_luan = ve_que(suc_khoe, so_ngay_nghi, quang_duong, tai_chinh, phuong_tien, nho_nha)


print("\nKET LUAN:")
for ly_do in ket_luan:
    print(ly_do)

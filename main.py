
tu_dien = {}
while True:
    print("==== MENU====")
    print("Chọn các lựa chọn bên dưới")
    print("1: Thêm từ vựng + nghĩa của nó vào từ điển")
    print("2: Tra cứu nghĩa của 1 từ vựng")
    print("3: Cập nhật nghĩa của 1 từ vựng")
    print("4: Xóa 1 từ vựng")
    print("5: Xóa toàn bộ từ vựng")
    print("6: In ra toàn bộ từ vựng")
    print("7: In ra toàn bộ từ điển theo cấu trúc: 'TỪ VỰNG : 'Ý NGHĨA'")
    print("8: Thoát chương trình")
    chon = int(input("Nhập lựa chọn của bạn: "))

    if chon == 1:
        tu_vung = input("Nhâp từ vựng muốn thêm: ")
        nghia = input("Nhập nghĩa của từ vựng: ")
        tu_dien[tu_vung] = nghia
        print("✅ Đã thêm")
    elif chon == 2:
        tu_vung = input("Nhập từ vựng muốn tra: ")
        nghia = tu_dien[tu_vung]
        print(f"Nghĩa của {tu_vung} là {tu_dien}")
    elif chon == 3:
        tu_vung = input("Nhâp từ vựng muốn cập nhật: ")
        nghia = input("Nhập nghĩa của từ vựng muốn cập nhật")
        tu_dien[tu_vung] = nghia
        print("✅ Đã cập nhật")
    elif chon == 4:
        tu_vung = input("Nhâp từ vựng muốn xóa: ")
        tu_dien.pop(tu_vung)
        print("✅ Đã xóa")
    elif chon == 5:
        tu_dien.clear()
        print("✅ Đã xóa toàn bộ từ vựng")
    elif chon == 6:
        for i in tu_dien.keys():
            print(f"Toàn bộ từ vựng: {i}")
    elif chon == 7:
        print("Toàn bộ từ điển gồm cả từ vựng và nghĩa:")
        for j, k in tu_dien.items():
            print(f"{j} : {k}")
    elif chon == 8:
        break
    else:
        print("Vui lòng chọn từ 1 đến 8")

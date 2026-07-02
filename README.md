# 📖 Từ Điển Cá Nhân – CLI

Ứng dụng từ điển đơn giản chạy trên **dòng lệnh (terminal)**, viết bằng **Python**. Cho phép bạn tự xây dựng và quản lý từ điển cá nhân của mình.

---

## ✨ Tính năng

| # | Chức năng |
|---|-----------|
| 1 | Thêm từ vựng và nghĩa vào từ điển |
| 2 | Tra cứu nghĩa của một từ |
| 3 | Cập nhật nghĩa của một từ đã có |
| 4 | Xóa một từ khỏi từ điển |
| 5 | Xóa toàn bộ từ vựng |
| 6 | In danh sách tất cả từ vựng |
| 7 | In toàn bộ từ điển theo cấu trúc `TỪ VỰNG : Ý NGHĨA` |
| 8 | Thoát chương trình |

---

## 🚀 Hướng dẫn sử dụng

### Yêu cầu

- Python **3.x**

### Chạy chương trình

```bash
python main.py
```

### Ví dụ

```
==== MENU====
Chọn các lựa chọn bên dưới
1: Thêm từ vựng + nghĩa của nó vào từ điển
...
Nhập lựa chọn của bạn: 1
Nhập từ vựng muốn thêm: apple
Nhập nghĩa của từ vựng: quả táo
✅ Đã thêm
```

---

## 🗂️ Cấu trúc dự án

```
Dictionary/
├── main.py       # File chương trình chính
└── README.md     # Tài liệu hướng dẫn
```

---

## 📌 Lưu ý

- Dữ liệu được lưu **trong bộ nhớ RAM**, sẽ bị mất khi thoát chương trình.
- Có thể mở rộng thêm tính năng lưu file (JSON/CSV) để giữ dữ liệu lâu dài.

---

## 📄 Giấy phép

Dự án mã nguồn mở theo giấy phép [MIT](LICENSE).

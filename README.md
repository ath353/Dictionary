# 📖 Dictionary – Từ điển Tiếng Anh CLI

A simple command-line dictionary application written in **Python**. The program lets you manage your own personal vocabulary list directly in the terminal — add, look up, update, and delete words with ease.

> ✍️ Giao diện hoàn toàn bằng **Tiếng Việt** — phù hợp cho người học tiếng Anh muốn tự xây dựng từ điển cá nhân.

---

## ✨ Features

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

## 🚀 Getting Started

### Prerequisites

- Python **3.x** installed on your machine.

### Run the application

```bash
python main.py
```

### Example usage

```
==== MENU====
Chọn các lựa chọn bên dưới
1: Thêm từ vựng + nghĩa của nó vào từ điển
2: Tra cứu nghĩa của 1 từ vựng
...
Nhập lựa chọn của bạn: 1
Nhập từ vựng muốn thêm: apple
Nhập nghĩa của từ vựng: quả táo
✅ Đã thêm
```

---

## 🗂️ Project Structure

```
Dictionary/
├── main.py       # Main application file
└── README.md     # Project documentation
```

---

## 🛠️ Tech Stack

- **Language**: Python 3
- **Data structure**: Python `dict` (in-memory storage)

---

## 📌 Notes

- Dữ liệu từ điển được lưu **trong bộ nhớ** (RAM) và sẽ bị mất khi thoát chương trình.
- Có thể mở rộng thêm tính năng lưu file (JSON/CSV) để giữ dữ liệu lâu dài.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

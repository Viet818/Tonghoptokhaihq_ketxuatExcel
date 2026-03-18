# 📊 XML Aggregator Pro

Công cụ tổng hợp dữ liệu từ các tệp XML tờ khai hải quan sang tệp Excel một cách nhanh chóng và chuyên nghiệp.

## ✨ Tính năng chính

- **Giao diện Web chuyên nghiệp**: Sử dụng Streamlit để tải lên và xử lý nhiều tệp XML cùng lúc.
- **Trích xuất dữ liệu thông minh**: Tự động đọc các thông tin quan trọng như số tờ khai, mã loại hình, thông tin người xuất khẩu, trị giá hóa đơn...
- **Xuất dữ liệu ra Excel**: Tải về kết quả dưới dạng tệp `.xlsx` được định dạng sẵn.
- **Xử lý hàng loạt**: Hỗ trợ xử lý nhanh số lượng lớn tệp XML thông qua giao diện hoặc mã nguồn (CLI).

## 🛠️ Cài đặt

1. Đảm bảo bạn đã cài đặt Python (phiên bản 3.7 trở lên).
2. Cài đặt các thư viện cần thiết:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Cách sử dụng

### Cách 1: Sử dụng giao diện Web (Streamlit)
Phù hợp cho người dùng muốn thao tác trực quan:
```bash
streamlit run app.py
```

### Cách 2: Sử dụng Script tổng hợp (CLI)
Phù hợp để xử lý nhanh các tệp XML trong cùng thư mục:
```bash
python aggregate_xml.py
```

## 📁 Cấu trúc dự án

- `app.py`: Ứng dụng Streamlit chính với giao diện người dùng.
- `aggregate_xml.py`: Script xử lý tệp XML cục bộ và xuất Excel.
- `requirements.txt`: Danh sách các thư viện Python cần thiết.
- `*.xml`: Các tệp dữ liệu mẫu mẫu đầu vào.

---
*Phát triển bởi đội ngũ chuyên nghiệp.*

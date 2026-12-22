# Promoting research on cyber threat intelligence sharing in ecosystems

**Tái lập khung nghiên cứu về các yếu tố ảnh hưởng đến hoạt động chia sẻ thông tin tình báo mối đe dọa mạng**

## 1. Thông tin sinh viên

- Họ và tên: Mai Nguyễn Trường Duy
- Mã số sinh viên: 1150070006
- Lớp: 11ĐHTMĐT
- Khóa: 2022 - 2026
- Môn học: An toàn và bảo mật hệ thống thông tin
- Giảng viên hướng dẫn: ThS. Phạm Trọng Huynh
- Trường: Đại học Tài nguyên và Môi trường TP. Hồ Chí Minh

## 2. Thông tin bài báo gốc

- Tên bài báo: Promoting research on cyber threat intelligence sharing in ecosystems
- Tác giả: Chon Abraham, France Bélanger, Sally Daultrey
- Năm xuất bản: 2025
- Tạp chí: Journal of Cybersecurity
- DOI: https://doi.org/10.1093/cybsec/tyaf016

## 3. Giới thiệu đề tài

Đề tài tập trung tái lập các kết quả được công bố trong bài báo về hoạt động chia sẻ thông tin tình báo mối đe dọa mạng (Cyber Threat Intelligence Sharing).

Chương trình sử dụng Python để chuẩn hóa dữ liệu, tái dựng các bảng và sơ đồ nghiên cứu, phân tích chủ đề thứ cấp từ các trích dẫn được công bố và đối chiếu 10 yếu tố trong khung nghiên cứu của nhóm tác giả.

## 4. Mục tiêu thực hiện

- Thu thập và xử lý dữ liệu từ bài báo gốc.
- Tái dựng các bảng và sơ đồ nghiên cứu bằng Python.
- Thực hiện phân tích chủ đề thứ cấp.
- Đối chiếu kết quả tái lập với nội dung bài báo gốc.
- Trực quan hóa và kiểm tra kết quả thực hiện.

## 5. Môi trường và công nghệ sử dụng

- Hệ điều hành: Windows.
- Ngôn ngữ lập trình: Python 3.13.
- Pandas: Xử lý và thống kê dữ liệu.
- Openpyxl: Đọc dữ liệu Excel.
- Matplotlib: Vẽ biểu đồ và trực quan hóa kết quả.
- Draw.io: Thiết kế sơ đồ quy trình tái lập.

## 6. Cấu trúc project

| Thư mục hoặc tệp | Nội dung |
|---|---|
| input/ | Dữ liệu đầu vào phục vụ quá trình tái lập |
| output/ | Bảng dữ liệu, biểu đồ và kết quả thực thi |
| diagrams/ | Sơ đồ quy trình tái lập nghiên cứu |
| evidence/ | Hình ảnh minh chứng kết quả thực thi |
| reproduce_cti.py | Mã nguồn chính của chương trình |
| requirements.txt | Danh sách thư viện cần cài đặt |
| README.md | Giới thiệu và hướng dẫn thực thi |

## 7. Hướng dẫn cài đặt và chạy chương trình

### Bước 1. Tải mã nguồn

```cmd
git clone https://github.com/Mai-Duy-04/MaiNguyenTruongDuy_1150070006_11DHTMDT_ATVBMHTTT.git
```

### Bước 2. Truy cập thư mục project

```cmd
cd MaiNguyenTruongDuy_1150070006_11DHTMDT_ATVBMHTTT
```

### Bước 3. Cài đặt các thư viện

```cmd
python -m pip install -r requirements.txt
```

### Bước 4. Chạy chương trình

```cmd
python reproduce_cti.py
```

Sau khi thực thi thành công, kết quả thống kê được hiển thị trên cửa sổ dòng lệnh. Các bảng dữ liệu, biểu đồ và báo cáo kiểm tra được lưu trong thư mục output/.

## 8. Kết quả thực hiện

### 8.1. Kết quả tái dựng dữ liệu công bố

| Nội dung | Kết quả |
|---|---:|
| Số công trình nghiên cứu trong Table 1 | 7 |
| Số nhóm chuyên gia trong Table 2 | 4 |
| Tổng số chuyên gia | 40 |
| Số mục trong Table 3 | 35 |
| Số mục sau khi làm sạch bản dữ liệu bổ sung | 34 |

### 8.2. Kết quả phân tích chủ đề thứ cấp

| Nội dung | Kết quả |
|---|---:|
| Số trích dẫn được phân tích | 8 |
| Số lượt gán mã được giữ lại | 16 |
| Số lượt gán mã bị loại | 2 |
| Số trích dẫn chỉ sử dụng làm ngữ cảnh | 1 |
| Số yếu tố quan sát được | 9/10 |

### 8.3. Kết quả đối chiếu khung nghiên cứu

| Mức độ đối chiếu | Số yếu tố | Tỷ lệ |
|---|---:|---:|
| Nhất quán | 6 | 60% |
| Nhất quán một phần | 3 | 30% |
| Chưa đủ bằng chứng | 1 | 10% |
| Tổng cộng | 10 | 100% |

### 8.4. Kết quả trực quan hóa

- Sơ đồ các thành phần trong hoạt động chia sẻ CTI.
- Sơ đồ khung nghiên cứu gồm 10 yếu tố.
- Biểu đồ phân bố các nhóm chuyên gia.
- Biểu đồ tần suất mã hóa các yếu tố.
- Biểu đồ đối chiếu mức độ nhất quán.

Các hình ảnh và bảng dữ liệu tương ứng được lưu trong thư mục output/.

## 9. Giới hạn nghiên cứu

Do không tiếp cận được dữ liệu phỏng vấn ban đầu của 40 chuyên gia, đề tài chỉ thực hiện tái dựng các kết quả đã công bố và phân tích chủ đề thứ cấp trên những trích dẫn có sẵn trong bài báo.

Kết quả tái lập chưa thể thay thế toàn bộ quá trình phỏng vấn, thu thập và mã hóa dữ liệu của nhóm tác giả.

## 10. Kết luận

Chương trình Python đã tái dựng được các bảng dữ liệu và sơ đồ nghiên cứu dựa trên nội dung được công bố trong bài báo gốc. Kết quả phân tích thứ cấp giúp đối chiếu các yếu tố ảnh hưởng đến hoạt động chia sẻ CTI trong phạm vi dữ liệu hiện có.

Project được thực hiện phục vụ đồ án cuối kỳ môn An toàn và bảo mật hệ thống thông tin.

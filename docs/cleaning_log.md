# Nhật ký làm sạch

Giai đoạn hiện tại khảo sát dữ liệu. Các phép ánh xạ mã không có ngày sang 0 và chia hệ số cho biến định lượng chỉ áp dụng trên bản chiếu dùng cho thống kê và hình vẽ. Mã gốc có trong các bảng tần suất.

| Ngày | Biến | Quy tắc | Lý do | Số bản ghi ảnh hưởng | Người xác nhận |
| --- | --- | --- | --- | --- | --- |

Bảng dành cho các quyết định của giai đoạn làm sạch.

## Giai đoạn 3 — Quy tắc đề xuất cho giai đoạn làm sạch

Giới hạn phạm vi theo DIABETE4 và ánh xạ nhãn đã được ghi trong [bảng thiết kế nhãn](../results/tables/02_data_selection/target_mapping.csv). Đây là quyết định thiết kế nghiên cứu. Các quy tắc dưới đây đang chờ nhóm duyệt và chưa áp dụng lên tập trung gian.

| Thuộc tính | Quy tắc dự kiến |
| --- | --- |
| _BMI5 | Xác nhận thang ×100, chia 100 trên dữ liệu phân tích; rà miền và ngoại lai với đơn vị thật. |
| GENHLTH | Giữ thứ tự 1–5; tách mã 7 và 9, giữ dấu vết ô trống. |
| PHYSHLTH | Giữ 1–30; 88 biểu thị 0 ngày; tách 77, 99 và ô trống. |
| MENTHLTH | Giữ 1–30; 88 biểu thị 0 ngày; tách 77, 99 và ô trống. |
| CHCKDNY2 | Xác nhận 1 Có, 2 Không; tách 7 không rõ, 9 từ chối và ô trống nếu có. |
| CVDINFR4 | Xác nhận 1 Có, 2 Không; tách 7 không rõ, 9 từ chối và ô trống nếu có. |
| EXERANY2 | Xác nhận 1 Có, 2 Không; tách 7 không rõ, 9 từ chối và ô trống nếu có. |
| SMOKE100 | Xác nhận 1 Có, 2 Không; tách 7 không rõ, 9 từ chối và ô trống nếu có. |
| DRNKANY6 | Giữ 1/2; tách 7 và 9, mã 9 gộp từ chối hoặc thiếu. |
| _AGEG5YR | Giữ 1–13; 14 là không rõ, từ chối hoặc thiếu. |
| _SEX | Xác nhận 1 và 2; rà giá trị ngoài miền. |
| EDUCA | Kiểm tra thứ tự 1–6 và tách mã 9. |
| INCOME3 | Giữ thứ tự 1–11; tách 77 và 99. |
| PRIMINS2 | Giữ 1–10 và 88 không có bảo hiểm; tách 77 và 99. |
| MEDCOST1 | Xác nhận 1 Có, 2 Không; tách 7 không rõ, 9 từ chối và ô trống nếu có. |
| CHECKUP1 | Giữ 1–4 theo thứ tự, 8 chưa từng khám là nhóm hợp lệ; tách 7 và 9. |

Kiểm tra ô trống theo luồng hỏi và tách mã không xác định nếu bảng mã phân biệt được. Giữ mã gốc của khóa để truy vết. Nếu mô hình cần học tham số điền thiếu hoặc ra quyết định dựa trên phân bố, sử dụng tập huấn luyện.

## Giai đoạn 4 — Quy tắc đã áp dụng

| Biến | Thao tác | Ô đổi giá trị | Ô thiếu tăng |
| --- | --- | ---: | ---: |
| _BMI5 | chia 100 và đổi tên BMI; giữ ô trống; ngoài miền đã xác minh → NaN | 400.600 | 0 |
| GENHLTH | 7→NaN (Không biết hoặc không chắc); 9→NaN (Từ chối); giữ ô trống; ngoài miền đã xác minh → NaN | 1.202 | 1.202 |
| PHYSHLTH | 88→0; 77→NaN (Không biết hoặc không chắc); 99→NaN (Từ chối); giữ ô trống; ngoài miền đã xác minh → NaN | 270.033 | 10.397 |
| MENTHLTH | 88→0; 77→NaN (Không biết hoặc không chắc); 99→NaN (Từ chối); giữ ô trống; ngoài miền đã xác minh → NaN | 269.279 | 7.674 |
| CHCKDNY2 | 7→NaN (Không biết hoặc không chắc); 9→NaN (Từ chối); giữ ô trống; ngoài miền đã xác minh → NaN | 1.662 | 1.662 |
| CVDINFR4 | 7→NaN (Không biết hoặc không chắc); 9→NaN (Từ chối); giữ ô trống; ngoài miền đã xác minh → NaN | 2.770 | 2.770 |
| EXERANY2 | 7→NaN (Không biết hoặc không chắc); 9→NaN (Từ chối); giữ ô trống; ngoài miền đã xác minh → NaN | 1.183 | 1.183 |
| SMOKE100 | 7→NaN (Không biết hoặc không chắc); 9→NaN (Từ chối); giữ ô trống; ngoài miền đã xác minh → NaN | 2.429 | 2.429 |
| DRNKANY6 | 7→NaN (Không biết hoặc không chắc); 9→NaN (Từ chối hoặc thiếu); giữ ô trống; ngoài miền đã xác minh → NaN | 42.322 | 42.322 |
| _AGEG5YR | 14→NaN (Không biết, từ chối hoặc thiếu); giữ ô trống; ngoài miền đã xác minh → NaN | 7.971 | 7.971 |
| _SEX | giữ ô trống; ngoài miền đã xác minh → NaN | 0 | 0 |
| EDUCA | 9→NaN (Từ chối); giữ ô trống; ngoài miền đã xác minh → NaN | 2.190 | 2.190 |
| INCOME3 | 77→NaN (Không biết hoặc không chắc); 99→NaN (Từ chối); giữ ô trống; ngoài miền đã xác minh → NaN | 75.077 | 75.077 |
| PRIMINS2 | giữ 88; 77→NaN (Không biết hoặc không chắc); 99→NaN (Từ chối); giữ ô trống; ngoài miền đã xác minh → NaN | 17.808 | 17.808 |
| MEDCOST1 | 7→NaN (Không biết hoặc không chắc); 9→NaN (Từ chối); giữ ô trống; ngoài miền đã xác minh → NaN | 1.510 | 1.510 |
| CHECKUP1 | giữ 8; 7→NaN (Không biết hoặc không chắc); 9→NaN (Từ chối); giữ ô trống; ngoài miền đã xác minh → NaN | 5.060 | 5.060 |
| SEQNO | Bóc phần bao literal bytes, giữ chữ số | 441.934 | 0 |

Tổng cộng **1.543.030 ô** đổi giá trị hoặc cách biểu diễn. Số giá trị ngoài miền đã xác minh là 0 trước xử lý và 0 sau xử lý. Cả số dòng và nhãn giữ nguyên. Có 8.672 dòng sau dòng đầu của các nhóm có cùng bộ 16 đặc trưng. Khóa khảo sát vẫn duy nhất nên giữ từng bản ghi.

Các giá trị ngoài ngưỡng IQR được giữ. Khi Codebook gộp “không được hỏi hoặc bị thiếu”, nguyên nhân từng ô chưa xác định được từ tập đã chọn. Giữ ô thiếu để xem xét cách xử lý sau khi chia tập. [Kiểm toán theo mã](../results/tables/03_data_cleaning/special_values_handling.csv) · [Tỷ lệ thiếu](../results/tables/03_data_cleaning/missing_before_after.csv) · [IQR](../results/tables/03_data_cleaning/outlier_analysis.csv)

## Giai đoạn 6 — Ranh giới làm sạch và tiền xử lý

Các phép điền thiếu, mã hóa và đổi thang chỉ chạy bên trong pipeline trên bản trong bộ nhớ. Tệp làm sạch giữ nguyên. Các tham số median, mode, giá trị nhóm Không rõ và số ô điền theo tập được ghi trong bảng kiểm toán. [Tham số điền thiếu](../results/tables/05_preprocessing/imputation_parameters.csv) · [Kiểm toán số ô](../results/tables/05_preprocessing/missing_before_after.csv)

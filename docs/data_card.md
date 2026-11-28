# Data Card — CDC BRFSS 2024

- **Nguồn gốc** [CDC BRFSS 2024](https://www.cdc.gov/brfss/annual_data/annual_2024.html).
- **Nguồn tải** [Kaggle, Rudrita Rahman](https://www.kaggle.com/datasets/rudritarahman/cdc-brfss-survey-data-2024). Metadata Kaggle công bố phiên bản 2 và giấy phép CC0 (Public Domain). Số phiên bản gắn với lần tải của tệp cục bộ chưa được xác minh độc lập.
- **Tệp đầu vào** brfss_survey_data_2024.csv, 457,670 bản ghi và 301 cột. Tác giả Kaggle mô tả việc chuyển từ SAS sang CSV bằng Pandas. XPT giữ để đối chiếu.
- **Đơn vị quan sát** Một bản ghi phỏng vấn của một người trưởng thành.
- **Đối tượng và phương pháp** Người từ 18 tuổi trở lên ngoài cơ sở tập trung, trả lời phỏng vấn qua điện thoại bàn hoặc di động. CDC tổng hợp và áp dụng trọng số khảo sát. [Tổng quan phương pháp](https://www.cdc.gov/brfss/annual_data/2024/pdf/Overview_2024-508.pdf)
- **Phạm vi** Kỳ khảo sát 2024 tại 49 tiểu bang, District of Columbia, Guam, Puerto Rico và Quần đảo Virgin thuộc Mỹ. Tệp công khai thiếu Tennessee.
- **Biến mục tiêu dự kiến** DIABETE4, tình trạng từng được thông báo mắc đái tháo đường theo tự báo cáo. Mã tiền đái tháo đường và thai kỳ cần được quy định riêng khi thiết kế bài toán.
- **Chất lượng** 66,613,951 ô trống (48.36%), 0 dòng trùng hoàn toàn sau dòng đầu của mỗi nhóm, 0 dòng thiếu khóa và 0 dòng thuộc nhóm lặp khóa ghép. Có trường chuỗi mang biểu diễn literal bytes từ CSV. Phép sàng lọc miền số áp dụng được cho 272 cột. Có 14 cột mang giá trị ngoài những miền liệt kê, cần xác minh mã ghép và cách biểu diễn. Xem [bảng kiểm tra từng cột](../results/tables/01_data_understanding/column_quality.csv).
- **Hạn chế** Khảo sát cắt ngang, tự khai báo, nhạy với sai số nhớ lại, sai lệch không trả lời và khả năng tiếp cận chẩn đoán. Mô-đun tự chọn và câu hỏi rẽ nhánh tạo ra ô trống theo thiết kế. Codebook đôi khi gộp không được hỏi với thiếu phản hồi. Tỷ lệ báo cáo ở giai đoạn này là tỷ lệ mẫu chưa dùng trọng số. Dữ liệu hỗ trợ phân loại tình trạng tự báo cáo và khảo sát mối liên hệ. Dự báo ca mắc mới và chẩn đoán lâm sàng cần dữ liệu phù hợp riêng.

## Giai đoạn 3 — Phạm vi nhị phân

Tệp [brfss_2024_selected.csv](../data/interim/brfss_2024_selected.csv) gồm **441.934 dòng × 23 cột**. Bố cục gồm 16 đặc trưng, nhãn gốc DIABETE4, nhãn Diabetes_binary và năm trường khảo sát giữ riêng. Nhãn 0 có 376.125 bản ghi (85,11%). Nhãn 1 có 65.809 bản ghi (14,89%).

Phạm vi so sánh mã 1 với mã 3. Mã 2 thuộc nhóm chỉ được thông báo mắc đái tháo đường trong thai kỳ. Mã 4 được thống kê riêng và có thể trích lại từ Raw Data cho nghiên cứu mở rộng. Mã 7, 9 và ô trống thiếu nhãn xác định. Các tỷ lệ là tỷ lệ thô của mẫu trong phạm vi. [Bảng quy tắc và số lượng](../results/tables/02_data_selection/target_mapping.csv)

Pha lựa chọn giữ nguyên ô trống, mã khảo sát và cách biểu diễn của các ô gốc được xuất. Các trường bệnh đồng mắc và tiếp cận khám có thể phản ánh biến chứng, chăm sóc sau chẩn đoán hoặc khả năng được thông báo mắc bệnh. [Bảng đặc trưng](../results/tables/02_data_selection/selected_features.csv)

## Giai đoạn 4 — Tập đã làm sạch

Tệp [brfss_2024_cleaned.csv](../data/interim/brfss_2024_cleaned.csv) có **441.934 dòng × 23 cột**, gồm 16 đặc trưng, hai trường nhãn và năm trường khảo sát giữ riêng. Phân bố nhãn giữ nguyên với 376.125 dòng nhãn 0 và 65.809 dòng nhãn 1.

Các đặc trưng có 78.308 ô trống trước xử lý và 257.563 ô thiếu sau xử lý. Phần tăng 179.255 đến từ mã khảo sát không xác định. Khóa ghép _STATE + SEQNO vẫn duy nhất. Đơn vị của BMI là kg/m². [So sánh trước và sau](../results/tables/03_data_cleaning/dataset_before_after.csv) · [Kiểm tra SHA-256](../results/tables/03_data_cleaning/input_integrity.csv)

## Giai đoạn 5 — Phân hoạch và phạm vi EDA

Training có 309.353 dòng. Validation có 66.290 dòng, Testing có 66.291 dòng. Phân tầng theo Diabetes_binary với tỷ lệ mục tiêu 70/15/15 và random_state = 42. Danh sách phân hoạch theo khóa ghép phục vụ các giai đoạn sau.

EDA đặc trưng dùng Training và thống kê không trọng số. Validation và Testing dùng kiểm tra toàn vẹn phân hoạch và phân bố nhãn. Trường _LLCPWT, _STSTR và _PSU vẫn có trong tệp đã làm sạch. [Tổng hợp EDA](eda_summary.md) · [Bảng chia tập](../results/tables/04_eda/split_summary.csv)

## Giai đoạn 6 — Tập dùng cho mô hình

Phân hoạch EDA được tái sử dụng theo khóa ghép. CSV cơ sở giữ 16 đặc trưng và nhãn, với ô thiếu còn nguyên. Pipeline kiểm tra học từ 309.353 dòng Training, tạo 53 chiều cho mỗi tập. Nội dung Raw Data, dữ liệu trung gian và cấu hình phân hoạch khớp SHA‑256. [Tổng hợp tiền xử lý](preprocessing_summary.md)

## Giai đoạn 7 — Phạm vi huấn luyện

Các pipeline được fit trên Training. CV chỉ dùng Training và Validation dùng chọn ứng viên cùng ngưỡng. Testing được giữ cho đánh giá độc lập. Ứng viên đã khóa là Random Forest, với AP Validation 0,4248 và ngưỡng 0,236281217. [Tổng hợp huấn luyện](model_training_summary.md)

## Giai đoạn 8 — Phạm vi đánh giá Testing

Testing gồm 66.291 dòng theo phân hoạch khóa. Random Forest đã chọn đạt AP 0,4171 và ROC-AUC 0,8127, với F1 0,4592 tại ngưỡng đã khóa. Kiểm tra hiệu chỉnh và bootstrap mô tả mẫu Testing không trọng số. [Tổng hợp đánh giá](model_evaluation_summary.md)

# Giai đoạn 6 — Tiền xử lý BRFSS 2024

Tập dữ liệu BRFSS 2024 giữ 16 đặc trưng cơ sở theo tên hiện tại. Nhãn phản ánh tiền sử được thông báo mắc đái tháo đường theo tự khai báo. Pipeline học tham số từ Training đã khóa và kiểm tra transform trên Validation và Testing. Ba tệp CSV dùng cho giai đoạn mô hình ở dạng đã làm sạch, với ô thiếu còn nguyên.

## Kích thước và kiểm tra kỹ thuật

| Tập | X cơ sở | y | X sau pipeline | Nhãn 0 / Nhãn 1 | Ô thiếu đã điền trong pipeline |
| --- | ---: | ---: | ---: | ---: | ---: |
| Training | 309.353 × 16 | 309.353 | 309.353 × 53 | 263.287 / 46.066 | 180.452 |
| Validation | 66.290 × 16 | 66.290 | 66.290 × 53 | 56.419 / 9.871 | 38.542 |
| Testing | 66.291 × 16 | 66.291 | 66.291 × 53 | 56.419 / 9.872 | 38.569 |

Đầu ra cả ba tập hữu hạn và đồng nhất về số cột. Nhãn, số dòng và thứ tự đối chiếu với metadata giữ nguyên. Key ghép _STATE + SEQNO duy nhất trên ba tập. Có 45 mục kiểm tra đạt và 17 tệp đầu vào khớp SHA-256. CSV được đọc lại và so sánh từng trường, pipeline joblib được nạp lại và đối chiếu theo mẫu Training. [Kích thước trước và sau](../results/tables/05_preprocessing/dataset_before_after.csv) · [Kiểm tra rò rỉ](../results/tables/05_preprocessing/data_leakage_checks.csv) · [SHA‑256](../results/tables/05_preprocessing/input_integrity.csv)

## Quy tắc áp dụng cho 16 đặc trưng

| Biến | Điền thiếu | Tham số theo mã gốc | Ô thiếu Training | Đầu ra |
| --- | --- | ---: | ---: | --- |
| BMI | Median | 27,41 | 28.823 (9,32%) | StandardScaler |
| GENHLTH | Mode + chỉ báo thiếu | 3 | 837 (0,27%) | Mã thứ bậc + Chỉ báo thiếu |
| PHYSHLTH | Median | 0 | 7.297 (2,36%) | StandardScaler |
| MENTHLTH | Median | 0 | 5.406 (1,75%) | StandardScaler |
| CHCKDNY2 | Mode + chỉ báo thiếu | 2 | 1.135 (0,37%) | Mã nhị phân + Chỉ báo thiếu |
| CVDINFR4 | Mode + chỉ báo thiếu | 2 | 1.948 (0,63%) | Mã nhị phân + Chỉ báo thiếu |
| EXERANY2 | Mode + chỉ báo thiếu | 1 | 844 (0,27%) | Mã nhị phân + Chỉ báo thiếu |
| SMOKE100 | Mode + chỉ báo thiếu | 2 | 21.294 (6,88%) | Mã nhị phân + Chỉ báo thiếu |
| DRNKANY6 | Mode + chỉ báo thiếu | 1 | 29.669 (9,59%) | Mã nhị phân + Chỉ báo thiếu |
| _AGEG5YR | Mode + chỉ báo thiếu | 10 | 5.561 (1,80%) | Mã thứ bậc + Chỉ báo thiếu |
| _SEX | Mode + chỉ báo thiếu | 2 | 0 (0,00%) | Mã nhị phân + Chỉ báo thiếu |
| EDUCA | Mode + chỉ báo thiếu | 6 | 1.518 (0,49%) | Mã thứ bậc + Chỉ báo thiếu |
| INCOME3 | Nhóm Không rõ (one-hot) | -1 | 58.869 (19,03%) | One-hot |
| PRIMINS2 | Nhóm Không rõ (one-hot) | -1 | 12.597 (4,07%) | One-hot |
| MEDCOST1 | Mode + chỉ báo thiếu | 2 | 1.067 (0,34%) | Mã nhị phân + Chỉ báo thiếu |
| CHECKUP1 | Nhóm Không rõ (one-hot) | -1 | 3.587 (1,16%) | One-hot |

Median phù hợp với BMI và số ngày do phân phối lệch phải, có đuôi dài và giá trị cao hợp lệ. Chỉ báo giúp phân biệt giá trị quan sát với mode kỹ thuật, kể cả khi mode là “Có” hay “Không”. Với biến thứ bậc, giá trị điền là một mức có thật đi kèm cờ thiếu. Hiệu ứng theo từng bước hạng có thể không bằng nhau, nên cần kiểm tra giả định tuyến tính của Logistic Regression. INCOME3, PRIMINS2 và CHECKUP1 dùng nhóm Không rõ độc lập. Token -1 là ký hiệu nội bộ. OneHotEncoder bỏ qua nhóm mới chưa xuất hiện khi fit, tạo giá trị 0 cho nhóm cột tương ứng. [Quy tắc và nguồn Codebook](../results/tables/05_preprocessing/preprocessing_rules.csv) · [Thiếu trước/sau](../results/tables/05_preprocessing/missing_before_after.csv) · [Ý nghĩa từng chiều](../results/tables/05_preprocessing/feature_names.csv)

## Đổi thang và kết quả

| Biến | Trung bình sau điền | Hệ số scale | Mean sau đổi thang | SD tổng thể sau đổi thang |
| --- | ---: | ---: | ---: | ---: |
| BMI | 28,3776 | 6,2359 | 0,00 | 1,00 |
| PHYSHLTH | 4,4472 | 8,8035 | -0,00 | 1,00 |
| MENTHLTH | 4,2908 | 8,2573 | 0,00 | 1,00 |

Baseline gồm median + StandardScaler cho ba biến số, mode + ánh xạ có thứ tự cho biến nhị phân và thứ bậc, nhóm Không rõ + one-hot cho ba biến phân loại, cùng chỉ báo thiếu nhị phân và thứ bậc. Số chiều baseline **53** gồm 13 cột giữ tên gốc, 30 cột one-hot và 10 cờ thiếu. [Bảng chuẩn hóa](../results/tables/05_preprocessing/scaling_summary.csv) · [Tổng hợp mã hóa](../results/tables/05_preprocessing/encoding_summary.csv)

## Phương án thực nghiệm

- **Đặc trưng.** FS01 có 16 biến. FS02 có 14 biến sau khi bỏ CHCKDNY2 và CVDINFR4. FS03 có 13 biến sau khi bỏ PRIMINS2, MEDCOST1 và CHECKUP1. FS04 bỏ cả hai nhóm, còn 11 biến. Các phép thử cho biết mô hình phụ thuộc đến mức nào vào bệnh đồng mắc và tiếp cận chăm sóc.
- **Bản mở rộng.** Đã kiểm tra kỹ thuật ba nhóm BMI, PHYSHLTH, MENTHLTH và ba chỉ báo thiếu định lượng. FS01 mở rộng có **71 chiều**. Các biến số gốc vẫn được giữ. Tương tác BMI × tuổi và lựa chọn bằng Mutual Information để ở mức đề xuất. Nếu dùng Mutual Information, fit trong fold.
- **Lấy mẫu và trọng số.** Trọng số cân bằng học từ số đếm Training là 0,58748 cho nhãn 0 và 3,35772 cho nhãn 1. RandomOverSampler đã chạy thử trong bộ nhớ, cho 263.287 dòng mỗi lớp. Chưa thử SMOTENC. Nếu thử sau, điền thiếu và xác định cột phân loại trước lấy mẫu, lấy mẫu trước one-hot, cân nhắc thang số và kiểm tra miền các giá trị sinh ra.
- **Thuật toán.** Mặc định Logistic Regression dùng StandardScaler cho ba biến số. Decision Tree và Random Forest dùng cấu hình không đổi thang. GaussianNB có nhánh dense kiểm tra trên Training, ước lượng **125,09 MiB** cho ma trận Training float64, chưa gồm bản sao trung gian. Đầu vào hỗn hợp làm giả định Gaussian kém phù hợp ở một số cột. CategoricalNB cần rời rạc hóa biến số và nhóm chưa biết. RobustScaler và chuẩn hóa hạng có tùy chọn trong factory.

[Cấu hình đặc trưng](../results/tables/05_preprocessing/feature_set_configurations.csv) · [Biến dẫn xuất](../results/tables/05_preprocessing/feature_engineering_summary.csv) · [Phương án cân bằng](../results/tables/05_preprocessing/class_balance_strategies.csv)

## Kế hoạch Model Training

Dùng phân hoạch đã lưu và CSV chưa transform. Chạy DummyClassifier làm đối chứng ở Giai đoạn 7. Tạo pipeline chưa fit từ [module](../src/preprocessing.py), để mỗi fold tự fit imputer, encoder và scaler; sampler nằm bên trong bước fit nếu được bật. Chọn cấu hình trên Training và Validation. Dành Testing cho đánh giá cuối. Tệp joblib đã fit ở giai đoạn này chỉ phục vụ kiểm tra kỹ thuật. Phương án cơ sở chưa có kết quả hiệu năng phân loại.

## Tài liệu Chương 2

- [Tỷ lệ thiếu trước và sau](../results/figures/05_preprocessing/01_missing_before_after.png)
- [BMI và hai biến số ngày trước và sau đổi thang](../results/figures/05_preprocessing/02_numeric_scaling.png)
- [Số chiều cơ sở, mã hóa và mở rộng](../results/figures/05_preprocessing/03_feature_dimensions.png)
- [Phân bố nhãn theo phân hoạch](../results/figures/05_preprocessing/04_partition_labels.png)
- [Minh họa RandomOverSampler trên Training](../results/figures/05_preprocessing/05_random_oversampling.png)

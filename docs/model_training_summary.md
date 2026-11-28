# Giai đoạn 7 — Huấn luyện mô hình BRFSS 2024

Bài toán phân loại tiền sử được thông báo mắc đái tháo đường theo tự khai báo. Training dùng để fit và chạy Cross-validation. Validation dùng để so sánh các ứng viên và chọn ngưỡng. Testing được giữ cho đánh giá độc lập ở Giai đoạn 8.

## Phân hoạch và thiết kế thực nghiệm

| Tập | Số dòng | Nhãn 0 | Nhãn 1 |
| --- | ---: | ---: | ---: |
| Training | 309.353 | 263.287 | 46.066 |
| Validation | 66.290 | 56.419 | 9.871 |
| Testing | 66.291 | 56.419 | 9.872 |

Ghép theo khóa đã lưu, dùng 16 tên đặc trưng CDC. Mỗi phép thử dùng chung StratifiedKFold 3 fold, shuffle=True, random_state=42. Pipeline fit lại imputer, mã hóa, đổi thang và sampler trong fold huấn luyện. Chọn bằng **Average Precision (AP)**, tức trung bình precision có trọng số theo mức tăng recall tại các điểm cắt. Metric nhị phân mặc định dùng ngưỡng 0,5 và nhãn dương 1. [Chi tiết từng fold](../results/tables/06_model_training/cross_validation_fold_results.csv) · [Tổng hợp CV](../results/tables/06_model_training/cross_validation_summary.csv)

## Thuật toán và baseline

Dummy dự đoán lớp thường gặp. Logistic Regression dùng sigmoid trên tổng có trọng số và regularization điều chỉnh bởi C. Cây tìm điểm chia theo Gini hoặc Entropy, với giới hạn độ sâu và kích thước lá. Rừng lấy trung bình xác suất từ các cây đa dạng nhờ bootstrap và chọn đặc trưng ngẫu nhiên. GaussianNB dùng Bayes với giả định độc lập có điều kiện và phân phối Gaussian, một đơn giản hóa đáng kể đối với one-hot và biến nhị phân.

| Mô hình | AP CV ± SD | AP Validation | Accuracy Validation | Recall Validation | F1 Validation |
| --- | ---: | ---: | ---: | ---: | ---: |
| DummyClassifier | 0,1489 ± 0,0000 | 0,1489 | 0,8511 | 0,0000 | 0,0000 |
| Logistic Regression | 0,4065 ± 0,0029 | 0,4078 | 0,8554 | 0,1591 | 0,2468 |
| Decision Tree | 0,3990 ± 0,0029 | 0,4007 | 0,8540 | 0,1304 | 0,2101 |
| Random Forest | 0,4241 ± 0,0030 | 0,4248 | 0,8559 | 0,0725 | 0,1304 |
| GaussianNB | 0,3077 ± 0,0033 | 0,3078 | 0,7102 | 0,6464 | 0,3991 |

Dummy có thể đạt Accuracy cao khi dự đoán lớp 0 cho mọi người, với Recall bằng 0. [Bảng baseline và đủ chỉ số](../results/tables/06_model_training/baseline_results.csv) · [Hình baseline](../results/figures/06_model_training/01_baselines.png)

## So sánh cân bằng lớp trên Training CV

| Mô hình | Phương án | AP | Precision | Recall | F1 | Fit mỗi fold (giây) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Logistic Regression | Gốc | 0,4065 | 0,5350 | 0,1518 | 0,2365 | 2,30 |
| Decision Tree | Gốc | 0,3990 | 0,5360 | 0,1307 | 0,2099 | 4,10 |
| Random Forest | Gốc | 0,4241 | 0,6378 | 0,0649 | 0,1177 | 16,31 |
| Logistic Regression | Trọng số | 0,4052 | 0,3171 | 0,7540 | 0,4465 | 2,23 |
| Decision Tree | Trọng số | 0,3994 | 0,2960 | 0,7879 | 0,4303 | 4,34 |
| Random Forest | Trọng số | 0,4219 | 0,3088 | 0,7875 | 0,4436 | 13,54 |
| Logistic Regression | Lấy mẫu lại | 0,4058 | 0,3975 | 0,5060 | 0,4452 | 3,15 |
| Decision Tree | Lấy mẫu lại | 0,3950 | 0,3860 | 0,5305 | 0,4464 | 5,74 |

Class weight được tính riêng khi fit từng fold. RandomOverSampler thử tỷ lệ thiểu số/đa số 0,5 trên Logistic và cây. Fold đánh giá giữ phân bố gốc. Rừng lấy mẫu lại và SMOTENC dành cho thử nghiệm mở rộng. GaussianNB không nhận class_weight trực tiếp. [So sánh cân bằng](../results/tables/06_model_training/imbalance_strategy_comparison.csv) · [Biểu đồ](../results/figures/06_model_training/04_imbalance.png)

## Tìm kiếm siêu tham số

Logistic thử C 0,01 đến 10 với L2, và C 0,1 hoặc 1 với L1 và solver liblinear. Cây thử Gini/Entropy, độ sâu 7–14 và số quan sát tối thiểu mỗi lá. Rừng thử 48/64 cây với hai tổ hợp độ sâu, kích thước lá và số đặc trưng xem xét mỗi lần chia. GaussianNB thử var_smoothing từ 1e-11 đến 1e-3. CSV lưu lưới chính xác và từng ứng viên. Thời gian bên dưới đo toàn bộ lưới của thuật toán, gồm CV và chấm điểm. Lưới không tự refit; notebook refit ứng viên thắng bằng Training trong bước Validation.

| Mô hình | Cân bằng | Thắng lưới | AP CV | Thời gian lưới (giây) |
| --- | --- | --- | ---: | ---: |
| Logistic Regression | Gốc | {"C": 10.0, "solver": "lbfgs", "l1_ratio": 0.0, "max_iter": 500} | 0,4065 | 208,91 |
| Decision Tree | Trọng số | {"criterion": "gini", "max_depth": 12, "min_samples_leaf": 25, "min_samples_split": 50} | 0,3951 | 51,93 |
| Random Forest | Gốc | {"n_estimators": 64, "max_depth": 17, "min_samples_leaf": 18, "max_features": 0.45} | 0,4222 | 240,18 |
| GaussianNB | Gốc | {"var_smoothing": 0.001} | 0,3664 | 10,94 |

| Mô hình | AP CV cơ sở → thắng lưới | AP Validation cơ sở → thắng lưới |
| --- | ---: | ---: |
| Logistic Regression | 0,4065 → 0,4065 | 0,4078 → 0,4078 |
| Decision Tree | 0,3990 → 0,3951 | 0,4007 → 0,3995 |
| Random Forest | 0,4241 → 0,4222 | 0,4248 → 0,4233 |
| GaussianNB | 0,3077 → 0,3664 | 0,3078 → 0,3676 |

[Bảng thử lưới](../results/tables/06_model_training/hyperparameter_search_results.csv) · [So sánh trước/sau](../results/tables/06_model_training/baseline_vs_tuned.csv) · [Biểu đồ](../results/figures/06_model_training/05_baseline_vs_tuned.png)

## Tập đặc trưng và biến dẫn xuất

Giữ Logistic và các tham số cố định để so sánh FS01, FS02 (bỏ bệnh đồng mắc), FS03 (bỏ tiếp cận y tế) và FS04 (bỏ cả hai nhóm).

| Tập | AP CV ± SD | Chiều trung bình sau mã hóa |
| --- | ---: | ---: |
| FS01 | 0,4065 ± 0,0028 | 53 |
| FS02 | 0,3873 ± 0,0028 | 49 |
| FS03 | 0,3961 ± 0,0027 | 33 |
| FS04 | 0,3754 ± 0,0028 | 29 |

FS01 mở rộng với nhóm BMI, nhóm số ngày và cờ thiếu định lượng cho AP CV **0,4124**, so với **0,4065** của FS01 cơ sở. Đây là so sánh độ nhạy trong mô hình và phạm vi đã thử. [Bảng tập đặc trưng](../results/tables/06_model_training/feature_set_comparison.csv) · [Bảng tạo đặc trưng](../results/tables/06_model_training/feature_engineering_comparison.csv) · [Biểu đồ](../results/figures/06_model_training/06_feature_experiments.png)

## So sánh ứng viên trên Validation

| Mô hình | Tập | Cân bằng | AP CV ± SD | AP Validation | ROC-AUC | Fit (giây) | Dự đoán (giây) | MiB |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Random Forest | FS01 | Gốc | 0,4241 ± 0,0030 | 0,4248 | 0,8162 | 25,15 | 0,228 | 3,941 |
| Logistic Regression | FS01 | Gốc | 0,4124 ± 0,0036 | 0,4141 | 0,8115 | 2,80 | 0,121 | 0,003 |
| Decision Tree | FS01 | Trọng số | 0,3994 ± 0,0031 | 0,4019 | 0,8049 | 6,75 | 0,087 | 0,051 |
| GaussianNB | FS01 | Gốc | 0,3664 ± 0,0011 | 0,3676 | 0,7862 | 0,67 | 0,131 | 0,004 |
| DummyClassifier | FS01 | Gốc | 0,1489 ± 0,0000 | 0,1489 | 0,5000 | 0,49 | 0,083 | 0,002 |

Chọn **Random Forest** theo AP Validation **0,4248** sau khi chọn ứng viên theo AP CV của mỗi thuật toán. Ngưỡng được khóa ở **0,236281217** để tối đa F1 trên Validation; giữ đủ chữ số trong JSON. Fit là thời gian toàn pipeline; inference gồm transform và predict_proba. Phép đo tiền xử lý riêng dùng một lần fit-transform đại diện của mô hình thắng và ghi trong bảng thời gian. Rừng cần lưu nhiều cây; Logistic gọn và thuận tiện khi diễn giải hệ số; GaussianNB cần dense. [Đầy đủ chỉ số Validation](../results/tables/06_model_training/validation_model_comparison.csv) · [Thời gian](../results/tables/06_model_training/training_time_comparison.csv) · [Dung lượng](../results/tables/06_model_training/model_size_comparison.csv) · [AP và độ ổn định](../results/figures/06_model_training/03_ap_cv_validation.png)

## Ngưỡng khóa

| Ngưỡng | Precision | Recall | Specificity | F1 | TP | TN | FP | FN |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0,5 | 0,6427 | 0,0725 | 0,9929 | 0,1304 | 716 | 56.021 | 398 | 9.155 |
| 0,236281217 | 0,3892 | 0,5887 | 0,8384 | 0,4686 | 5.811 | 47.300 | 9.119 | 4.060 |

Thay đổi ngưỡng làm đổi số dương và sự đánh đổi giữa FP và FN. AP và ROC-AUC dựa trên xếp hạng nên giữ nguyên. Xác suất đầu ra chưa hiệu chỉnh; dữ liệu khảo sát không hỗ trợ suy luận nguy cơ mắc mới hoặc chẩn đoán lâm sàng. [Các điểm ngưỡng](../results/tables/06_model_training/threshold_analysis.csv) · [Ngưỡng đã khóa](../results/tables/06_model_training/selected_thresholds.csv) · [Biểu đồ](../results/figures/06_model_training/07_threshold.png)

## Kiểm soát rò rỉ và kế hoạch Giai đoạn 8

Có 25 mục kiểm tra đạt, 35 SHA-256 đầu vào giữ nguyên và năm pipeline nạp lại cho xác suất nhất quán. Có 30 cấu hình hoàn tất, với 90 kết quả fold và 0 cảnh báo hội tụ trong CV. Việc chọn nhiều cấu hình qua cùng các fold có thể khiến điểm CV lạc quan về cấu hình thắng. Validation đã dùng để chọn mô hình và ngưỡng. Ở Giai đoạn 8, nạp pipeline và ngưỡng từ cấu hình đã khóa để đánh giá trên Testing. Báo cáo AP, ROC-AUC, ma trận nhầm lẫn, Precision, Recall, F1 và Specificity. Có thể tiếp tục kiểm tra hiệu chỉnh xác suất, sai số theo nhóm và độ nhạy với bộ đặc trưng giống nhau trong các tập bằng một thực nghiệm riêng.

[Kiểm tra rò rỉ](../results/tables/06_model_training/data_leakage_checks.csv) · [SHA‑256](../results/tables/06_model_training/input_integrity.csv) · [Danh mục thực nghiệm](../results/tables/06_model_training/experiment_manifest.csv) · [Cấu hình đã khóa](../models/trained/selected_model.json)

## Chương 3 và Chương 4

Chương 3 dùng bảng phân hoạch, cấu hình mô hình, mô tả pipeline trong notebook, không gian tìm kiếm và luồng CV. Chương 4 dùng bảng baseline, cân bằng lớp, trước/sau tuning, FS01–FS04, kết quả Validation và ngưỡng. Các hình [Precision/Recall/F1](../results/figures/06_model_training/02_validation_prf.png), [AP CV/Validation](../results/figures/06_model_training/03_ap_cv_validation.png) và [thời gian fit/dự đoán](../results/figures/06_model_training/08_pipeline_times.png) có thể đưa trực tiếp vào báo cáo.

# Tổng hợp kiểm tra và kết quả đồ án BRFSS 2024

Rà soát ngày 28/11/2026. Đồ án khảo sát khả năng phân loại **tiền sử từng được thông báo mắc đái tháo đường theo tự khai báo** từ BRFSS 2024. Nhãn 1 tương ứng với DIABETE4 = 1, nhãn 0 tương ứng với DIABETE4 = 3. Các kết quả thể hiện khả năng phân biệt trong mẫu khảo sát cắt ngang. [Định nghĩa nhãn và phạm vi](../results/tables/02_data_selection/target_mapping.csv) · [Data Card](data_card.md)

## 1. Kiểm kê Giai đoạn 1–9

| Giai đoạn | Tệp | Notebook | Bảng CSV kết quả | Hình PNG |
| --- | ---: | ---: | ---: | ---: |
| 1 · Setup Project | 9 | 0 | 0 | 0 |
| 2 · Data Understanding | 21 | 1 | 12 | 6 |
| 3 · Data Selection | 11 | 1 | 6 | 3 |
| 4 · Data Cleaning | 21 | 1 | 12 | 5 |
| 5 · EDA | 62 | 1 | 17 | 41 |
| 6 · Data Preprocessing | 30 | 1 | 12 | 5 |
| 7 · Model Training | 61 | 1 | 20 | 8 |
| 8 · Model Evaluation | 65 | 1 | 31 | 25 |
| 9 · Dashboard | 17 | 0 | 1 | 8 |

Tổng **297 tệp** thuộc Giai đoạn 1–9. Cột bảng CSV chỉ đếm các bảng trong thư mục kết quả từng giai đoạn. Mỗi tệp gán một giai đoạn chính, kể cả tài liệu có lịch sử cập nhật. Số đếm gồm checkpoint CV kỹ thuật và minh chứng Dashboard vừa bổ sung. Phạm vi kiểm kê loại trừ môi trường .venv, cache Python và sáu tệp bàn giao của đợt tổng hợp. Setup và Dashboard dùng hướng dẫn/mã nguồn riêng. Bảy notebook từ Data Understanding đến Model Evaluation đều có kết quả thực thi và vượt kiểm tra cấu trúc. [Kiểm kê từng tệp](../results/tables/project_inventory.csv)

Có **80 mục đạt** và **1 mục còn thiếu**. Đã đọc lại mô hình và kiểm tra ngưỡng, ánh xạ đặc trưng, kết quả ma trận nhầm lẫn, các phân hoạch theo khóa và SHA‑256 từ những bảng đã lưu. Bộ dự đoán ẩn danh và khóa đối chiếu nội bộ được kiểm kê riêng. [Bảng kiểm tra cuối](../results/tables/final_project_checks.csv)

## 2. Dữ liệu và chất lượng

- **Nguồn thực tế.** CSV dùng trong đồ án có **457.670 bản ghi × 301 cột**. XPT cục bộ có cùng kích thước và thứ tự tên cột. CDC ghi 345 biến cho bản SAS Transport trên trang phát hành. Trong báo cáo dùng kích thước của phiên bản cục bộ, đồng thời ghi rõ nguồn gốc CDC và nguồn tải Kaggle. [Kích thước đo trực tiếp](../results/tables/01_data_understanding/overview.csv) · [Nguồn CDC](https://www.cdc.gov/brfss/annual_data/annual_2024.html) · [Nguồn Kaggle](https://www.kaggle.com/datasets/rudritarahman/cdc-brfss-survey-data-2024)
- **Chất lượng đầu vào.** Có **66.613.951 ô trống (48,36%)** trên 249 cột, hai cột trống hoàn toàn và không có dòng trùng hoàn toàn. Đếm ô trống tách khỏi mã khảo sát đặc biệt. [Hồ sơ chất lượng](../results/tables/01_data_understanding/quality_overview.csv) · [Mã khảo sát](../results/tables/01_data_understanding/value_quality.csv)
- **Chọn thuộc tính.** Còn **441.934 dòng × 23 cột**, với 16 đặc trưng, hai cột nhãn và năm trường khảo sát giữ riêng. **15.736 dòng** nằm ngoài phạm vi nhị phân, trong đó có thai kỳ, tiền đái tháo đường và nhãn không xác định. [Danh sách đặc trưng](../results/tables/02_data_selection/selected_features.csv) · [Kích thước trước và sau](../results/tables/02_data_selection/dataset_before_after.csv)
- **Làm sạch.** Quy đổi BMI sang kg/m², đổi mã 88 thành 0 ngày ở PHYSHLTH và MENTHLTH, giữ mã 88 hợp lệ ở PRIMINS2 và khôi phục chuỗi SEQNO. **1.543.030 ô** đổi giá trị hoặc cách biểu diễn. **179.255 ô** được nhận diện thêm là thiếu. Cả **441.934 dòng** và nhãn giữ nguyên. Giá trị trong miền Codebook được giữ kể cả khi IQR gắn cờ. [Quy tắc](../results/tables/03_data_cleaning/cleaning_rules.csv) · [Số ô thay đổi](../results/tables/03_data_cleaning/cleaning_summary.csv) · [IQR](../results/tables/03_data_cleaning/outlier_analysis.csv)

## 3. EDA và tiền xử lý

| Tập | Bản ghi | Nhãn 0 | Nhãn 1 |
| --- | ---: | ---: | ---: |
| Training | 309.353 | 263.287 | 46.066 |
| Validation | 66.290 | 56.419 | 9.871 |
| Testing | 66.291 | 56.419 | 9.872 |

Phân hoạch cố định 70/15/15, phân tầng theo nhãn với seed 42. EDA đặc trưng dùng Training không trọng số. BMI có trung vị **27,41 kg/m²**, với trung vị theo nhãn 0 và 1 lần lượt **26,96** và **30,39**. INCOME3 thiếu **19,03%**, DRNKANY6 **9,59%**, BMI **9,32%**, PRIMINS2 **4,07%**. Có **1.489 bộ đặc trưng giống nhau** giữa Training và Testing với các khóa khác nhau. [Phân hoạch](../results/tables/04_eda/split_summary.csv) · [Định lượng theo nhãn](../results/tables/04_eda/numeric_by_target.csv) · [Dữ liệu thiếu](../results/tables/04_eda/missing_analysis.csv) · [Bộ đặc trưng trùng](../results/tables/04_eda/cross_split_feature_overlap.csv)

Pipeline cơ sở dùng median cho ba biến số, mode kèm chỉ báo thiếu cho biến nhị phân/thứ bậc và nhóm Không rõ riêng cho ba biến phân loại. Median học từ Training là **27,41**, **0**, **0**. Mô hình phù hợp dùng StandardScaler. Mã hóa cơ sở tạo **53 chiều**, bản FS01 mở rộng tạo **71 chiều**. Metadata và nhãn nằm ngoài ma trận đặc trưng. Các bước học tham số được fit trong từng fold khi huấn luyện. [Quy tắc 16 biến](../results/tables/05_preprocessing/preprocessing_rules.csv) · [Tham số](../results/tables/05_preprocessing/imputation_parameters.csv) · [Mã hóa](../results/tables/05_preprocessing/encoding_summary.csv) · [Chuẩn hóa](../results/tables/05_preprocessing/scaling_summary.csv)

## 4. Thiết kế và kết quả thực nghiệm

Dùng chung StratifiedKFold **3 fold** trên Training, shuffle và seed 42. Có **30 cấu hình** và **90 lượt CV**. AP là tiêu chí chọn. Validation được dùng để chọn mô hình và khóa ngưỡng theo F1. Testing dùng cho đánh giá cuối. DummyClassifier dự đoán lớp đa số, với Accuracy Validation **85,11%** và Recall **0%**. [Cấu hình](../results/tables/06_model_training/model_configurations.csv) · [Kết quả từng fold](../results/tables/06_model_training/cross_validation_fold_results.csv) · [Baseline](../results/tables/06_model_training/baseline_results.csv)

Tuning giúp GaussianNB tăng AP Validation từ **0,3078 lên 0,3676**. Logistic thắng lưới với C=10 và L2. Cấu hình Random Forest cơ sở có AP CV cao hơn cấu hình rừng thắng lưới, nên pipeline khóa vẫn là **48 cây**, độ sâu tối đa **14**, FS01 và phân bố lớp gốc. Class weight tăng Recall CV của Logistic ở 0,5 lên **0,7540** trong khi AP là **0,4052** so với **0,4065** khi dùng lớp gốc. RandomOverSampler thử trên Logistic và Decision Tree trong fold fit. SMOTENC ở mức đề xuất. [Thắng lưới](../results/tables/06_model_training/best_hyperparameters.csv) · [Trước và sau tuning](../results/tables/06_model_training/baseline_vs_tuned.csv) · [Mất cân bằng](../results/tables/06_model_training/imbalance_strategy_comparison.csv) · [Cấu hình khóa](../models/trained/selected_model.json)

| Mô hình | AP CV | AP Validation | AP Testing | ROC-AUC Testing | F1 Testing 0,5 | F1 Testing khóa |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DummyClassifier | 0,1489 | 0,1489 | 0,1489 | 0,5000 | 0,0000 | — |
| Logistic Regression | 0,4124 | 0,4141 | 0,4034 | 0,8089 | 0,2401 | 0,4551 |
| Decision Tree | 0,3994 | 0,4019 | 0,3955 | 0,8017 | 0,4234 | 0,4480 |
| Random Forest | 0,4241 | 0,4248 | 0,4171 | 0,8127 | 0,1205 | 0,4592 |
| GaussianNB | 0,3664 | 0,3676 | 0,3631 | 0,7841 | 0,4220 | 0,4284 |

AP là average precision theo mức tăng recall, khác diện tích PR-AUC dùng quy tắc hình thang. Mỗi mô hình trong bảng là ứng viên đã khóa từ Giai đoạn 7. [Đối chiếu các tập](../results/tables/07_model_evaluation/validation_vs_test.csv) · [Kết quả Testing](../results/tables/07_model_evaluation/test_model_comparison.csv) · [Đường Precision–Recall](../results/figures/07_model_evaluation/03_precision_recall.png)

Random Forest dùng ngưỡng **0.2362812174019289** đã khóa trên Validation. Trên Testing, chuyển từ 0,5 sang ngưỡng này tăng Recall từ **6,68%** lên **58,37%**, giảm FN từ **9.213** xuống **4.110** và làm FP tăng từ **409** lên **9.463**. Ở ngưỡng khóa, TP **5.762**, TN **46.956** và Precision **37,85%**. AP Testing bootstrap 95% **[0,4072; 0,4272]** trên mẫu không trọng số. [Phân tích ngưỡng](../results/tables/07_model_evaluation/threshold_sensitivity.csv) · [Ma trận](../results/tables/07_model_evaluation/confusion_matrix_results.csv) · [Bootstrap](../results/tables/07_model_evaluation/confidence_intervals.csv)

## 5. Phân tích lỗi, độ nhạy và giải thích

- **Error Analysis.** Recall nhóm 25–29 tuổi là **2,70%** (74 nhãn 1), nhóm 65–69 tuổi **66,22%** (1.492 nhãn 1). Một cặp có cả 16 biến giống nhau và cùng điểm khoảng 0,2910 mang hai nhãn tự khai khác nhau. Các khác biệt nhóm chưa điều chỉnh đồng thời yếu tố nền. [Hiệu năng từng nhóm](../results/tables/07_model_evaluation/subgroup_performance.csv) · [Trường hợp ẩn danh](../results/tables/07_model_evaluation/representative_error_cases.csv)
- **Ablation Study.** AP CV Logistic trên FS01–FS04 lần lượt **0,4065 / 0,3873 / 0,3961 / 0,3754**. Bản FS01 mở rộng đạt **0,4124**. Các kết quả phản ánh hiệu năng của Logistic trong các cấu hình đã thử. [Ablation](../results/tables/07_model_evaluation/ablation_analysis.csv) · [Tạo đặc trưng](../results/tables/07_model_evaluation/feature_engineering_analysis.csv)
- **Sensitivity Analysis.** Có thể so sánh C ở cùng solver/penalty. Lưới rừng thay đồng thời số cây, độ sâu và các tham số khác, nên biểu đồ thể hiện khác biệt giữa các cấu hình. Điểm Testing chỉ dùng hai ngưỡng xác định trước. [Độ nhạy siêu tham số](../results/tables/07_model_evaluation/hyperparameter_sensitivity.csv) · [Cân bằng lớp](../results/tables/07_model_evaluation/imbalance_sensitivity.csv) · [Hình ngưỡng](../results/figures/07_model_evaluation/12_threshold.png)
- **What-if.** 21 hồ sơ minh họa dùng cùng Random Forest. Điểm hồ sơ gốc khoảng **0,0792**, kịch bản kết hợp có điểm cao nhất khoảng **0,3378**. Kết quả mô tả phản ứng của pipeline trên các tổ hợp đã thử. [Kịch bản và giá trị trước/sau](../results/tables/07_model_evaluation/what_if_analysis.csv)
- **Feature Importance, Permutation Importance và SHAP.** Tuổi, sức khỏe tổng quát và BMI vào top 3 theo cả ba phương pháp. Với Permutation, xáo GENHLTH làm AP giảm trung bình **0,0606** trên 5.000 mẫu qua 5 lượt. Tree SHAP kiểm tra cộng tính trên 1.000 hồ sơ phân tầng và 4 ví dụ cục bộ. Các thước đo mô tả đóng góp vào điểm mô hình và phụ thuộc cấu hình, mẫu giải thích và tương quan giữa các biến. [MDI gộp](../results/tables/07_model_evaluation/grouped_feature_importance.csv) · [Permutation](../results/tables/07_model_evaluation/permutation_importance.csv) · [SHAP gộp](../results/tables/07_model_evaluation/grouped_shap_importance.csv) · [Beeswarm](../results/figures/07_model_evaluation/17_shap_beeswarm.png)
- **Hiệu chỉnh và tài nguyên.** Brier của Random Forest là **0,1050**. Thời gian đo là kết quả chạy cục bộ và phụ thuộc môi trường. Tỷ lệ mẫu được diễn giải trong phạm vi nhãn tự khai và chưa có xác thực ngoài BRFSS. [Calibration](../results/tables/07_model_evaluation/calibration_summary.csv) · [Thời gian và dung lượng](../results/tables/07_model_evaluation/runtime_comparison.csv)

## 6. Nghiên cứu liên quan, ứng dụng và phần còn thiếu

Đã xác minh ba bài gốc và lập trích dẫn APA 7th. Barua dùng ba lớp BRFSS 2024. Kung giữ bài toán nhị phân và có kiểm tra theo thời gian giữa hai năm. Muhammad nghiên cứu Tennessee 2023 và gộp nhóm thai kỳ, tiền đái tháo đường khác với đồ án. Các khác biệt này giới hạn việc so điểm trực tiếp. [Bài gốc và trích dẫn APA](references_verified.md) · [Ma trận đối chiếu](../results/tables/07_model_evaluation/related_studies_comparison.csv)

Dashboard có **năm trang, tám ảnh chụp trình duyệt và 13 mục kiểm thử**. Đã đối chiếu điểm, nhãn và ngưỡng của **21 hồ sơ What-if**. Ảnh mô phỏng thể hiện hồ sơ giả định W01 với điểm 0,0678 và nhãn mô hình 0. [Tóm tắt Dashboard](dashboard_summary.md) · [Bảng kiểm thử](../results/tables/08_dashboard/dashboard_test_results.csv) · [Danh mục minh chứng](report_evidence_index.md)

- [Contribution Log](contribution_log.md) có cấu trúc nhưng chưa ghi đóng góp từng thành viên. Thông tin này do nhóm tự xác nhận.
- Các mục về lâm sàng, dân số Hoa Kỳ và người Việt Nam cần giữ đúng giới hạn. Dữ liệu tự khai, cắt ngang và không trọng số trong đánh giá chính. Độ nhạy theo thiết kế khảo sát, kiểm định ngoài mẫu và hiệu chỉnh trên tập độc lập là hướng phát triển. [Thảo luận Giai đoạn 8](model_evaluation_summary.md)
- Thư mục report hiện chưa có bản thảo hoàn chỉnh. Bộ tài liệu này chuẩn bị số liệu và minh chứng để nhóm viết báo cáo.

[Tệp kiểm kê](../results/tables/project_inventory.csv) · [Danh mục minh chứng CSV](../results/tables/report_evidence_index.csv) · [Kết quả kiểm tra cuối](../results/tables/final_project_checks.csv)

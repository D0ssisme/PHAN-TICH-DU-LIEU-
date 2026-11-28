# Danh mục minh chứng cho báo cáo

Dùng các mục **Nội dung chính** cho lập luận và kết quả quan trọng. Các mục **Phụ lục** hỗ trợ đối chiếu, tái lập và cung cấp chi tiết bổ sung. Tên file trong bảng liên kết đến đường dẫn tương đối từ thư mục này. Tất cả đường dẫn tính từ gốc project nằm trong CSV.

[Danh mục CSV](../results/tables/report_evidence_index.csv) · [Tổng hợp đồ án](project_final_summary.md)

## 1. Giới thiệu bài toán, mục tiêu và câu hỏi nghiên cứu

| Mã | Tệp | Giai đoạn | Minh chứng | Số liệu chính | Ưu tiên |
| --- | --- | ---: | --- | --- | --- |
| MC01 | [README.md](../README.md) | 1 | Bối cảnh, nguồn dữ liệu, bố cục project và câu hỏi phân loại | BRFSS 2024; nhãn là tiền sử chẩn đoán theo tự khai báo | Nội dung chính |
| MC02 | [target_mapping.csv](../results/tables/02_data_selection/target_mapping.csv) | 3 | Định nghĩa đối tượng nghiên cứu và nhãn | DIABETE4 = 1 → 1; DIABETE4 = 3 → 0; 15.736 dòng ngoài phạm vi | Nội dung chính |

## 2. Nguồn dữ liệu và Data Card

| Mã | Tệp | Giai đoạn | Minh chứng | Số liệu chính | Ưu tiên |
| --- | --- | ---: | --- | --- | --- |
| MC03 | [data_card.md](../docs/data_card.md) | 2 | Nguồn, đơn vị quan sát và hạn chế | 457.670 người trả lời, 301 thuộc tính trong bản dùng | Nội dung chính |
| MC04 | [quality_overview.csv](../results/tables/01_data_understanding/quality_overview.csv) | 2 | Chất lượng trước xử lý | 66.613.951 ô trống (48,36%); 249 cột có thiếu; 0 dòng trùng | Nội dung chính |
| MC05 | [data_dictionary.md](../docs/data_dictionary.md) | 2 | Từ điển dữ liệu và nguồn diễn giải | 301 cột cơ sở; phân biệt kiểu lưu và ý nghĩa | Phụ lục |
| MC06 | [selected_features.csv](../results/tables/02_data_selection/selected_features.csv) | 3 | Đặc trưng và rủi ro rò rỉ theo nghiệp vụ | 16 đặc trưng, 5 nhóm | Nội dung chính |

## 3. EDA

| Mã | Tệp | Giai đoạn | Minh chứng | Số liệu chính | Ưu tiên |
| --- | --- | ---: | --- | --- | --- |
| MC07 | [descriptive_statistics.csv](../results/tables/04_eda/descriptive_statistics.csv) | 5 | Thống kê định lượng trên Training | BMI trung vị 27,41 kg/m²; hai biến số ngày có trung vị 0 | Nội dung chính |
| MC08 | [numeric_distributions.png](../results/figures/04_eda/univariate/numeric_distributions.png) | 5 | Histogram và boxplot | BMI và hai biến số ngày có đuôi phải | Nội dung chính |
| MC09 | [categorical_distributions.csv](../results/tables/04_eda/categorical_distributions.csv) | 5 | Tần suất biến mã mức | 13 cột phân loại/thứ bậc, mẫu số 309.353 | Phụ lục |
| MC10 | [bivariate_analysis.csv](../results/tables/04_eda/bivariate_analysis.csv) | 5 | Tỷ lệ nhãn theo nhóm và mẫu số | Sức khỏe xuất sắc 3,25%; kém 37,18% | Nội dung chính |
| MC11 | [bmi_age.png](../results/figures/04_eda/multivariate/bmi_age.png) | 5 | Phân tầng BMI × tuổi | Chênh 11,06 điểm % ở tuổi 45–49 và 14,84 ở tuổi 65–69 | Nội dung chính |
| MC12 | [feature_pair_associations.csv](../results/tables/04_eda/feature_pair_associations.csv) | 5 | Độ lớn liên hệ giữa các biến | 120 cặp; GENHLTH–PHYSHLTH Spearman 0,445 | Phụ lục |
| MC13 | [missing_by_label.png](../results/figures/04_eda/missing_values/missing_by_label.png) | 5 | Thiếu theo nhãn trên Training | INCOME3 thiếu 19,03% chung; 19,08% và 18,75% theo nhãn 0/1 | Nội dung chính |
| MC14 | [missing_patterns.csv](../results/tables/04_eda/missing_patterns.csv) | 5 | Các mẫu đồng thiếu | 6.599 dòng đồng thiếu BMI, SMOKE100, DRNKANY6 và INCOME3 | Phụ lục |

## 4. Tiền xử lý

| Mã | Tệp | Giai đoạn | Minh chứng | Số liệu chính | Ưu tiên |
| --- | --- | ---: | --- | --- | --- |
| MC15 | [cleaning_rules.csv](../results/tables/03_data_cleaning/cleaning_rules.csv) | 4 | Ánh xạ mã, BMI và ranh giới làm sạch | Giải mã ngày 88 → 0; giữ PRIMINS2 = 88 | Nội dung chính |
| MC16 | [cleaning_summary.csv](../results/tables/03_data_cleaning/cleaning_summary.csv) | 4 | Số ô đổi theo biến | 1.543.030 ô đổi giá trị hoặc biểu diễn | Nội dung chính |
| MC17 | [outlier_analysis.csv](../results/tables/03_data_cleaning/outlier_analysis.csv) | 4 | IQR sau giải mã | 13.285 BMI ngoài ngưỡng IQR; giữ các giá trị hợp lệ | Phụ lục |
| MC18 | [imputation_parameters.csv](../results/tables/05_preprocessing/imputation_parameters.csv) | 6 | Tham số điền thiếu | Median BMI 27,41; hai biến số ngày 0 | Nội dung chính |
| MC19 | [dataset_before_after.csv](../results/tables/05_preprocessing/dataset_before_after.csv) | 6 | Kích thước đầu vào và đầu ra | 16 → 53 cột; giữ nguyên số dòng từng tập | Nội dung chính |
| MC20 | [02_numeric_scaling.png](../results/figures/05_preprocessing/02_numeric_scaling.png) | 6 | Chuẩn hóa đại lượng | Mean xấp xỉ 0, SD tổng thể 1 trên Training | Nội dung chính |
| MC21 | [feature_names.csv](../results/tables/05_preprocessing/feature_names.csv) | 6 | Ánh xạ đầu ra tiền xử lý | 13 tên gốc, 30 one-hot, 10 chỉ báo | Phụ lục |

## 5. Phương pháp và thiết lập thực nghiệm

| Mã | Tệp | Giai đoạn | Minh chứng | Số liệu chính | Ưu tiên |
| --- | --- | ---: | --- | --- | --- |
| MC22 | [split_summary.csv](../results/tables/04_eda/split_summary.csv) | 5 | Phân hoạch cố định | 309.353 / 66.290 / 66.291; stratified seed 42 | Nội dung chính |
| MC23 | [model_configurations.csv](../results/tables/06_model_training/model_configurations.csv) | 7 | Cấu hình và quy trình thực nghiệm | 30 cấu hình, 3 fold chung, seed 42 | Nội dung chính |
| MC24 | [cross_validation_fold_results.csv](../results/tables/06_model_training/cross_validation_fold_results.csv) | 7 | Kết quả từng fold và thời gian | 90 lượt CV, theo dõi AP và hội tụ | Phụ lục |
| MC25 | [selected_model.json](../models/trained/selected_model.json) | 7 | Xác nhận thuật toán, tham số và ngưỡng | Random Forest FS01, 48 cây, ngưỡng 0,2362812174019289 | Phụ lục |

## 6. Kết quả và so sánh

| Mã | Tệp | Giai đoạn | Minh chứng | Số liệu chính | Ưu tiên |
| --- | --- | ---: | --- | --- | --- |
| MC26 | [baseline_results.csv](../results/tables/06_model_training/baseline_results.csv) | 7 | Baseline trên Validation | Dummy Accuracy 85,11%, Recall 0%; RF AP 0,4248 | Nội dung chính |
| MC27 | [best_hyperparameters.csv](../results/tables/06_model_training/best_hyperparameters.csv) | 7 | Siêu tham số thắng lưới | Logistic C=10, L2; RF thắng lưới 64 cây; mô hình khóa là RF cơ sở 48 cây | Nội dung chính |
| MC28 | [baseline_vs_tuned.csv](../results/tables/06_model_training/baseline_vs_tuned.csv) | 7 | Tác động của tuning | GaussianNB AP Validation 0,3078 → 0,3676 | Phụ lục |
| MC29 | [test_model_comparison.csv](../results/tables/07_model_evaluation/test_model_comparison.csv) | 8 | Đánh giá năm mô hình theo giao thức khóa | RF AP 0,4171, ROC-AUC 0,8127, F1 khóa 0,4592 | Nội dung chính |
| MC30 | [03_precision_recall.png](../results/figures/07_model_evaluation/03_precision_recall.png) | 8 | Đường Precision–Recall | Tỷ lệ nhãn 1 Testing 14,89%; RF AP 0,4171 | Nội dung chính |
| MC31 | [validation_vs_test.csv](../results/tables/07_model_evaluation/validation_vs_test.csv) | 8 | Đối chiếu tổng quát hóa | RF AP CV 0,4241; Validation 0,4248; Testing 0,4171 | Nội dung chính |
| MC32 | [confidence_intervals.csv](../results/tables/07_model_evaluation/confidence_intervals.csv) | 8 | Bất định trên Testing | 500 bootstrap; AP 95% [0,4072; 0,4272] | Phụ lục |
| MC33 | [12_threshold.png](../results/figures/07_model_evaluation/12_threshold.png) | 8 | Độ nhạy ngưỡng từ Validation | Testing chỉ tại 0,5 và 0,2362812174019289 | Nội dung chính |

## 7. Phân tích lỗi và thảo luận

| Mã | Tệp | Giai đoạn | Minh chứng | Số liệu chính | Ưu tiên |
| --- | --- | ---: | --- | --- | --- |
| MC34 | [confusion_matrix_results.csv](../results/tables/07_model_evaluation/confusion_matrix_results.csv) | 8 | Ma trận nhầm lẫn theo giao thức | RF khóa TP 5.762, TN 46.956, FP 9.463, FN 4.110 | Nội dung chính |
| MC35 | [error_group_statistics.csv](../results/tables/07_model_evaluation/error_group_statistics.csv) | 8 | Đặc điểm TP, TN, FP, FN | 16 biến; số ngày và BMI dùng thống kê định lượng | Phụ lục |
| MC36 | [09_subgroup_errors.png](../results/figures/07_model_evaluation/09_subgroup_errors.png) | 8 | Tỷ lệ FP/FN theo tuổi, giới, BMI | Recall 2,70% ở 25–29 tuổi so với 66,22% ở 65–69 tuổi | Nội dung chính |
| MC37 | [representative_error_cases.csv](../results/tables/07_model_evaluation/representative_error_cases.csv) | 8 | Trường hợp ẩn danh, ô thiếu và gần ngưỡng | Một cặp có cùng 16 biến và cùng điểm 0,2910 nhưng khác nhãn | Phụ lục |
| MC38 | [ablation_analysis.csv](../results/tables/07_model_evaluation/ablation_analysis.csv) | 8 | Ablation, cùng fold trên Logistic | AP FS01–FS04 là 0,4065 / 0,3873 / 0,3961 / 0,3754 | Nội dung chính |
| MC39 | [feature_engineering_analysis.csv](../results/tables/07_model_evaluation/feature_engineering_analysis.csv) | 8 | Ảnh hưởng biến dẫn xuất trên Logistic | 53 chiều AP 0,4065; 71 chiều AP 0,4124 | Phụ lục |
| MC40 | [11_hyperparameters.png](../results/figures/07_model_evaluation/11_hyperparameters.png) | 8 | So sánh độ nhạy cấu hình đã thử | Của rừng là so sánh tổ hợp, không cô lập từng tham số | Phụ lục |
| MC41 | [imbalance_sensitivity.csv](../results/tables/07_model_evaluation/imbalance_sensitivity.csv) | 8 | Tác động của class weight và oversampling | Logistic Recall CV class weight 0,7540; AP 0,4052 | Nội dung chính |
| MC42 | [15_importance_permutation.png](../results/figures/07_model_evaluation/15_importance_permutation.png) | 8 | Đặt MDI và giảm AP cạnh nhau | Tuổi, sức khỏe tổng quát và BMI đều vào top 3 | Nội dung chính |
| MC43 | [feature_importance.csv](../results/tables/07_model_evaluation/feature_importance.csv) | 8 | MDI chi tiết sau mã hóa | 53 cột mã hóa, tổng trọng số 1 | Phụ lục |
| MC44 | [permutation_importance.csv](../results/tables/07_model_evaluation/permutation_importance.csv) | 8 | Giảm AP sau xáo biến gốc | 5.000 dòng × 5 lượt; GENHLTH giảm AP khoảng 0,0606 | Phụ lục |
| MC45 | [17_shap_beeswarm.png](../results/figures/07_model_evaluation/17_shap_beeswarm.png) | 8 | SHAP có dấu trong không gian điểm lớp 1 | 1.000 dòng Testing phân tầng; tuổi, sức khỏe, BMI đứng đầu | Nội dung chính |
| MC46 | [grouped_shap_importance.csv](../results/tables/07_model_evaluation/grouped_shap_importance.csv) | 8 | Tổng hợp SHAP theo biến gốc | 16 biến; cộng có dấu trước khi lấy trị tuyệt đối | Phụ lục |
| MC47 | [related_studies_comparison.csv](../results/tables/07_model_evaluation/related_studies_comparison.csv) | 8 | Đối chiếu nghiên cứu gốc | Ba DOI; khác định nghĩa nhãn, trọng số và giao thức | Nội dung chính |

## 8. Ứng dụng

| Mã | Tệp | Giai đoạn | Minh chứng | Số liệu chính | Ưu tiên |
| --- | --- | ---: | --- | --- | --- |
| MC48 | [01_tong_quan.png](../results/figures/08_dashboard/01_tong_quan.png) | 9 | Ảnh giao diện chạy thật | 66.291 Testing; AP 0,4171 | Nội dung chính |
| MC49 | [02_kham_pha_du_lieu.png](../results/figures/08_dashboard/02_kham_pha_du_lieu.png) | 9 | Bộ lọc biến và khám phá BMI | Nhóm BMI có mẫu số và tỷ lệ nhãn trên Training | Nội dung chính |
| MC50 | [03_danh_gia_nguong_khoa.png](../results/figures/08_dashboard/03_danh_gia_nguong_khoa.png) | 9 | Random Forest ở ngưỡng khóa | Recall 58,37%, F1 0,4592 | Nội dung chính |
| MC51 | [04_danh_gia_nguong_mac_dinh.png](../results/figures/08_dashboard/04_danh_gia_nguong_mac_dinh.png) | 9 | Ảnh đối chiếu với ngưỡng 0,5 | Recall 6,68%, F1 0,1205 | Phụ lục |
| MC52 | [05_giai_thich_mo_hinh.png](../results/figures/08_dashboard/05_giai_thich_mo_hinh.png) | 9 | Xem SHAP trong Dashboard | 16 đặc trưng gốc | Nội dung chính |
| MC53 | [06_form_mo_phong.png](../results/figures/08_dashboard/06_form_mo_phong.png) | 9 | Form mô phỏng 16 trường | Hồ sơ giả định W01 và ô có thể khai không rõ | Phụ lục |
| MC54 | [07_ket_qua_mo_phong.png](../results/figures/08_dashboard/07_ket_qua_mo_phong.png) | 9 | Kết quả từ pipeline khóa | W01 điểm 0,0678, nhãn mô hình 0 | Nội dung chính |
| MC55 | [08_what_if.png](../results/figures/08_dashboard/08_what_if.png) | 9 | What-if tương tác trên Dashboard | Kịch bản BMI và đường ngưỡng khóa | Nội dung chính |
| MC56 | [dashboard_test_results.csv](../results/tables/08_dashboard/dashboard_test_results.csv) | 9 | Kiểm thử UI và tính nhất quán suy luận | 13 mục đạt, gồm đối chiếu 21 hồ sơ | Phụ lục |

## 9. Kết luận và hướng phát triển

| Mã | Tệp | Giai đoạn | Minh chứng | Số liệu chính | Ưu tiên |
| --- | --- | ---: | --- | --- | --- |
| MC57 | [model_evaluation_summary.md](../docs/model_evaluation_summary.md) | 8 | Giới hạn và hướng phát triển dựa trên kết quả | Nhãn tự khai, mẫu không trọng số; chưa đối chiếu ngoài BRFSS | Nội dung chính |
| MC58 | [calibration_summary.csv](../results/tables/07_model_evaluation/calibration_summary.csv) | 8 | Cơ sở thảo luận hiệu chỉnh | Brier RF 0,1050; chưa hiệu chỉnh ngoài mẫu | Phụ lục |

## 10. Phụ lục

| Mã | Tệp | Giai đoạn | Minh chứng | Số liệu chính | Ưu tiên |
| --- | --- | ---: | --- | --- | --- |
| MC59 | [01_data_understanding.ipynb](../notebooks/01_data_understanding.ipynb) | 2 | Truy vết khảo sát dữ liệu | 457.670 × 301 và 28 biến tiềm năng | Phụ lục |
| MC60 | [06_model_training.ipynb](../notebooks/06_model_training.ipynb) | 7 | Truy vết huấn luyện | Tuning trên Training và khóa ngưỡng trên Validation | Phụ lục |
| MC61 | [07_model_evaluation.ipynb](../notebooks/07_model_evaluation.ipynb) | 8 | Truy vết đánh giá | Năm pipeline, 500 bootstrap và SHAP | Phụ lục |
| MC62 | [input_integrity.csv](../results/tables/07_model_evaluation/input_integrity.csv) | 8 | Bằng chứng kiểm tra đầu vào | 77 tệp được đối chiếu SHA-256 tại Giai đoạn 8 | Phụ lục |
| MC63 | [ai_usage_log.md](../docs/ai_usage_log.md) | 1 | Nhật ký AI hỗ trợ | Ghi phạm vi hỗ trợ theo các giai đoạn | Phụ lục |
| MC64 | [contribution_log.md](../docs/contribution_log.md) | 1 | Mẫu nhật ký đóng góp của nhóm | Chưa có mục theo thành viên đã xác nhận | Phụ lục |

# Giai đoạn 8 — Đánh giá, phân tích lỗi và giải thích mô hình

Testing gồm **66.291 dòng**, với **56.419 nhãn 0** và **9.872 nhãn 1**. Random Forest FS01 cơ sở và ngưỡng **0.2362812174019289** được đọc từ cấu hình khóa. Kết quả là thống kê mẫu không trọng số về tiền sử được thông báo mắc đái tháo đường theo tự khai báo. [Tập đánh giá](../results/tables/07_model_evaluation/test_dataset_summary.csv) · [Cấu hình khóa](../models/trained/selected_model.json)

## Hiệu năng Testing

| Pipeline | Ngưỡng | Accuracy | Balanced Acc. | Precision | Recall | Specificity | F1 | ROC-AUC | AP |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| DummyClassifier | 0,5 | 0,8511 | 0,5000 | 0,0000 | 0,0000 | 1,0000 | 0,0000 | 0,5000 | 0,1489 |
| Logistic Regression | 0,5 | 0,8532 | 0,5655 | 0,5242 | 0,1557 | 0,9753 | 0,2401 | 0,8089 | 0,4034 |
| Logistic Regression | Khóa từ Validation | 0,7771 | 0,7144 | 0,3578 | 0,6250 | 0,8038 | 0,4551 | 0,8089 | 0,4034 |
| Decision Tree | 0,5 | 0,6769 | 0,7263 | 0,2883 | 0,7967 | 0,6559 | 0,4234 | 0,8017 | 0,3955 |
| Decision Tree | Khóa từ Validation | 0,7704 | 0,7107 | 0,3490 | 0,6256 | 0,7958 | 0,4480 | 0,8017 | 0,3955 |
| Random Forest | 0,5 | 0,8549 | 0,5298 | 0,6170 | 0,0668 | 0,9928 | 0,1205 | 0,8127 | 0,4171 |
| Random Forest | Khóa từ Validation | 0,7953 | 0,7080 | 0,3785 | 0,5837 | 0,8323 | 0,4592 | 0,8127 | 0,4171 |
| GaussianNB | 0,5 | 0,7881 | 0,6772 | 0,3554 | 0,5192 | 0,8352 | 0,4220 | 0,7841 | 0,3631 |
| GaussianNB | Khóa từ Validation | 0,7528 | 0,6988 | 0,3267 | 0,6219 | 0,7757 | 0,4284 | 0,7841 | 0,3631 |

AP là tiêu chí chính, tích hợp Precision theo các bước tăng Recall. Điểm này giữ nguyên khi đổi ngưỡng. Dummy cho AP bằng tỷ lệ lớp dương và không nhận diện được bản ghi nhãn 1. [Bảng đầy đủ](../results/tables/07_model_evaluation/test_model_comparison.csv) · [ROC](../results/figures/07_model_evaluation/02_roc.png) · [Precision–Recall](../results/figures/07_model_evaluation/03_precision_recall.png)

## Random Forest và tổng quát hóa

AP trung bình CV là **0,4241 ± 0,0030**, Validation **0,4248**, Testing **0,4171**. Chênh Testing so với Validation là **-0,0077**. F1 tại ngưỡng khóa trên Validation là **0,4686** và trên Testing là **0,4592**. Đây là đối chiếu giữa các phần của cùng kỳ khảo sát.

| Ngưỡng trên Testing | TP | TN | FP | FN |
| --- | ---: | ---: | ---: | ---: |
| 0,5 | 659 | 56.010 | 409 | 9.213 |
| Khóa từ Validation | 5.762 | 46.956 | 9.463 | 4.110 |

Giảm ngưỡng giúp giảm số âm tính giả từ 9.213 xuống 4.110. FNR tương ứng giảm từ 93,32% xuống 41,63%, đồng thời FP tăng từ 409 lên 9.463. Hai ngưỡng do giai đoạn trước quy định. [Validation và Testing](../results/tables/07_model_evaluation/validation_vs_test.csv) · [Ma trận số đếm và chuẩn hóa](../results/tables/07_model_evaluation/confusion_matrix_results.csv) · [Hai ngưỡng](../results/figures/07_model_evaluation/07_rf_two_thresholds.png)

Khoảng tin cậy percentile 95% từ 500 bootstrap i.i.d. trên Testing tại ngưỡng đã khóa.

- **AP** 0,4171 [0,4072, 0,4272].
- **ROC_AUC** 0,8127 [0,8084, 0,8169].
- **F1** 0,4592 [0,4507, 0,4672].

Thiết kế này xem từng bản ghi là đơn vị lấy mẫu lại và chưa điều chỉnh tầng, cụm hay trọng số khảo sát. [Bảng khoảng tin cậy](../results/tables/07_model_evaluation/confidence_intervals.csv)

## Phân tích lỗi

Trung vị BMI của FP là **31,25 kg/m²**, FN **27,52 kg/m²**. Bảng mô tả lưu trung vị, tứ phân vị, min/max cho biến số và tần suất cho mã mức của cả 16 đặc trưng theo TP, TN, FP, FN. [Đặc điểm nhóm lỗi](../results/tables/07_model_evaluation/error_group_statistics.csv) · [Điểm và BMI ở FP/FN](../results/figures/07_model_evaluation/08_fp_fn.png)

Trong các nhóm tuổi đủ cỡ mẫu theo tiêu chí phân tích, Recall chạy từ **2,70%** ở nhóm 25–29 (n=3.459, nhãn 1=74) đến **66,22%** ở nhóm 65–69 (n=6.972, nhãn 1=1.492). Recall ở Nam và Nữ lần lượt là **58,75%** và **58,00%**. Trong nhóm thu nhập quan sát được, Recall của nhóm Từ 75 nghìn USD là **40,69%** và của nhóm Dưới 35 nghìn USD là **73,03%**. Các so sánh chưa điều chỉnh đồng thời tuổi, bệnh đồng mắc và tình trạng thiếu. [Hiệu năng theo nhóm](../results/tables/07_model_evaluation/subgroup_performance.csv) · [FPR/FNR theo tuổi, giới tính, BMI](../results/figures/07_model_evaluation/09_subgroup_errors.png)

Ví dụ FP E028949 có điểm 0,7140 và FN E011040 có điểm 0,0050. Cặp E041960 và E013258 có cùng bộ 16 đầu vào, cùng điểm 0,2910 và khác nhãn tự khai. Ví dụ gần ngưỡng minh họa độ nhạy của quyết định. Có thể xem xét tác động của dữ liệu thiếu và các biến chưa đo được, nhưng tài liệu hiện tại chưa xác định nguyên nhân từng lỗi. [Trường hợp ẩn danh](../results/tables/07_model_evaluation/representative_error_cases.csv)

## Ablation, tạo đặc trưng và độ nhạy

| Logistic | Số biến cơ sở | AP CV ± SD | Chênh AP so với FS01 | Chênh tương đối |
| --- | ---: | ---: | ---: | ---: |
| FS01 | 16 | 0,4065 ± 0,0028 | 0,0000 | 0,00% |
| FS02 | 14 | 0,3873 ± 0,0028 | -0,0192 | -4,73% |
| FS03 | 13 | 0,3961 ± 0,0027 | -0,0104 | -2,55% |
| FS04 | 11 | 0,3754 ± 0,0028 | -0,0311 | -7,65% |

Loại bệnh đồng mắc cho AP giảm nhiều hơn loại nhóm tiếp cận y tế trong phép thử này. Bản 71 chiều đạt **0,4124** so với **0,4065** ở bản 53 chiều. Đây là kết quả của Logistic Regression. [Ablation](../results/tables/07_model_evaluation/ablation_analysis.csv) · [Tạo đặc trưng](../results/tables/07_model_evaluation/feature_engineering_analysis.csv)

AP trên lưới Logistic nằm trong **0,4059–0,4065**. Có thể đối chiếu C trong cùng họ solver/penalty. Lưới cây có cặp Gini giữ nguyên cỡ lá để so độ sâu. Cỡ lá của cây và số cây/độ sâu của rừng không được cô lập ở mọi cấu hình. Với GaussianNB, chỉ var_smoothing đổi và khoảng AP quan sát được là **0,3077–0,3664**. [Độ nhạy siêu tham số](../results/tables/07_model_evaluation/hyperparameter_sensitivity.csv)

Logistic dùng class weight cho Recall CV **0,7540** so với **0,1518** ở cấu hình gốc, trong khi AP lần lượt **0,4052** và **0,4065**. Kết quả lấy mẫu lại chỉ có cho Logistic và Decision Tree. Biểu đồ ngưỡng giữ đường Validation và chỉ đánh dấu hai điểm Testing đã định trước. [Cân bằng lớp](../results/tables/07_model_evaluation/imbalance_sensitivity.csv) · [Ngưỡng Validation và hai điểm Testing](../results/figures/07_model_evaluation/12_threshold.png)

## What-if

Điểm hồ sơ gốc **0,0792**. Hồ sơ giả định thay đổi trường ghi trong bảng, giữ các trường khác. Hỗ trợ Training tính ở lân cận BMI ±2 và cùng mã tuổi, vận động, sức khỏe tổng quát, bảo hiểm. Tổ hợp hỗ trợ thấp cần đọc thận trọng. Chênh điểm giữa các hồ sơ mô tả phản ứng của mô hình.

| Kịch bản | Số hồ sơ | Khoảng điểm | Dự đoán nhãn 1 | Hỗ trợ Training tối thiểu |
| --- | ---: | ---: | ---: | ---: |
| BMI | 5 | 0,0661–0,1941 | 0 | 204 |
| Nhóm tuổi | 5 | 0,0448–0,2023 | 0 | 95 |
| Vận động | 2 | 0,0792–0,1090 | 0 | 106 |
| Sức khỏe tổng quát | 5 | 0,0286–0,1815 | 0 | 12 |
| Kết hợp | 4 | 0,0144–0,3378 | 2 | 5 |

[Bảng trước/sau](../results/tables/07_model_evaluation/what_if_analysis.csv) · [Biểu đồ](../results/figures/07_model_evaluation/14_what_if.png)

## Giải thích mô hình

| Phương pháp | Ba biến đứng đầu (giá trị theo thước đo riêng) |
| --- | --- |
| MDI | GENHLTH (0,2029), _AGEG5YR (0,1676), BMI (0,1588) |
| Giảm AP khi xáo cột | GENHLTH (0,0606), _AGEG5YR (0,0569), BMI (0,0564) |
| SHAP theo biến gốc | _AGEG5YR (0,0409), GENHLTH (0,0399), BMI (0,0334) |

MDI gộp giảm impurity qua cột mã hóa và có thể thiên về biến nhiều điểm chia. Permutation đo giảm AP sau xáo trên 5.000 dòng Testing, 5 lượt, seed 42. Xáo biến tương quan có thể phá vỡ các tổ hợp thực tế. Tree SHAP dùng 1.000 dòng Testing phân tầng, thêm 4 ví dụ gần ngưỡng, và nền là tần suất đường đi trong cây từ Training. Chế độ tree_path_dependent cho kết quả cộng đúng về điểm lớp 1. Thử nghiệm interventional có một trường hợp vượt dung sai nên không dùng cho kết quả bàn giao. Sai số cộng tính lớn nhất **2.58e-15**. Khi tổng hợp, cộng SHAP có dấu trong từng biến gốc trước khi lấy trị tuyệt đối và trung bình. Hệ số Logistic ở dạng log-odds trên các biến đã biến đổi. [MDI và Permutation](../results/figures/07_model_evaluation/15_importance_permutation.png) · [SHAP nhóm](../results/figures/07_model_evaluation/16_shap_summary_bar.png) · [Beeswarm](../results/figures/07_model_evaluation/17_shap_beeswarm.png) · [Phụ thuộc BMI/tuổi](../results/figures/07_model_evaluation/18_shap_dependence.png) · [Ví dụ waterfall FN](../results/figures/07_model_evaluation/19_shap_waterfall_FN.png)

## Hiệu chỉnh và chi phí

Brier của Random Forest là **0,1050**, so với **0,1267** của điểm hằng bằng tỷ lệ nhãn 1 trong mẫu, dùng làm tham chiếu mô tả. Brier kết hợp ảnh hưởng của độ phân giải và hiệu chỉnh. Đường hiệu chỉnh cho phép xem mức lệch theo khoảng, với số dòng lưu kèm. Điểm chưa trải qua bước calibration riêng. [Brier và điểm trung bình](../results/tables/07_model_evaluation/calibration_summary.csv) · [Đường hiệu chỉnh](../results/figures/07_model_evaluation/20_calibration.png)

| Mô hình | Fit Training (s) | Fit/fold trung bình (s) | Lưới của thuật toán (s) | Inference Testing (s) | Dung lượng (byte) |
| --- | ---: | ---: | ---: | ---: | ---: |
| DummyClassifier | 0,49 | 0,37 | — | 0,168 | 2.335 |
| Random Forest | 25,15 | 16,31 | 240,18 | 0,321 | 4.132.567 |
| GaussianNB | 0,67 | 0,44 | 10,94 | 0,148 | 4.187 |
| Logistic Regression | 2,80 | 2,54 | 208,91 | 0,121 | 3.442 |
| Decision Tree | 6,75 | 4,34 | 51,93 | 0,094 | 53.246 |

Fit gồm cả tiền xử lý. Inference gồm transform và predict_proba đo một lượt, với giới hạn BLAS một luồng và cấu hình song song của mô hình đã lưu. Logistic gọn hơn rừng và dễ đọc hệ số. Cây đơn có thể đọc theo đường dẫn. GaussianNB có giả định phân phối và độc lập mạnh. Random Forest đạt AP cao nhất trong giao thức của nhóm với chi phí lưu trữ và suy luận lớn hơn. [Bảng thời gian](../results/tables/07_model_evaluation/runtime_comparison.csv) · [Môi trường](../results/metrics/07_model_evaluation/evaluation_environment.json)

## Đối chiếu nghiên cứu

- **Barua và cộng sự (2026)**. Cùng năm khảo sát; khác số lớp, bộ biến và cách chia mẫu. [10.1186/s12982-026-03175-4](https://link.springer.com/article/10.1186/s12982-026-03175-4)
- **Kung và cộng sự (2026)**. Nhãn tương đồng; khác độ tuổi tối thiểu 35, địa bàn mô-đun, trọng số và kiểm tra theo thời gian. [10.7150/ijms.137605](https://pmc.ncbi.nlm.nih.gov/articles/PMC13685035/)
- **Muhammad và cộng sự (2025)**. Cùng họ khảo sát và nhãn tự khai; khác bang, năm, cách gộp nhãn và giao thức. [10.1177/21501319251400546](https://pmc.ncbi.nlm.nih.gov/articles/PMC12669510/)

Các bài khác nhau về mẫu, nhãn, trọng số và giao thức kiểm tra. Bảng đối chiếu lưu số mẫu, đầu vào, thuật toán, thước đo và cách giải thích. [Bảng đối chiếu bài gốc](../results/tables/07_model_evaluation/related_studies_comparison.csv)

## Giới hạn, sử dụng và Giai đoạn 9

Dữ liệu cắt ngang và nhãn tự khai có sai số nhớ lại và chênh lệch khả năng tiếp cận chẩn đoán. Bệnh đồng mắc, tự đánh giá sức khỏe và tiếp xúc hệ thống y tế có thể phản ánh trạng thái sau chẩn đoán. Mẫu mất cân bằng và không có xét nghiệm để xác nhận nhãn, nên vẫn còn nhiều FP/FN ở ngưỡng khóa. Đồ án cho thấy khả năng phân loại tương đối và những đặc trưng mô hình sử dụng trong BRFSS. Việc áp dụng cho người Việt Nam cần dữ liệu kiểm định riêng để đánh giá thay đổi phân bố, nhóm dân số và cách đo lường.

Dashboard nên hiển thị rõ nhãn nghiên cứu, điểm mô hình, ngưỡng khóa, hạn chế hiệu chỉnh và lựa chọn dùng hồ sơ giả định. Chỉ trình bày thống kê theo nhóm và mã trường hợp cần thiết. Tệp đối chiếu khóa thuộc phạm vi nội bộ. Giữ ngưỡng và pipeline khóa trong cấu hình triển khai. Kiểm định theo trọng số và thiết kế khảo sát, hiệu chỉnh trên tập độc lập và xác thực ngoài mẫu là các hướng mở rộng.

Kiểm tra lặp trên cả 66.291 dòng cho cùng nhãn dự đoán, AP, ROC-AUC và F1. Sai khác lớn nhất giữa các điểm Random Forest là 2,22 × 10⁻¹⁶, nên mã băm của CSV dự đoán có thể khác giữa hai lượt chạy dù kết quả đánh giá nhất quán.

## Bảng và hình cho báo cáo

Ưu tiên bảng Testing theo hai giao thức, ma trận nhầm lẫn, bảng FP/FN theo nhóm, Ablation, Sensitivity, What-if, MDI/Permutation, SHAP và thời gian. Các hình phù hợp gồm ROC, Precision–Recall, so Validation với Testing, tỷ lệ lỗi theo tuổi/giới tính/BMI, ngưỡng, SHAP và calibration. [Danh mục phân tích](../results/tables/07_model_evaluation/experiment_manifest.csv) · [Kiểm tra rò rỉ](../results/tables/07_model_evaluation/data_leakage_checks.csv) · [SHA-256](../results/tables/07_model_evaluation/input_integrity.csv)


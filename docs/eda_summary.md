# Giai đoạn 5 — Phân tích khám phá BRFSS 2024

EDA dùng **309.353 dòng Training và 16 đặc trưng**, với tỷ lệ mẫu không trọng số. Nhãn 1 phản ánh tiền sử được thông báo mắc đái tháo đường theo tự khai báo. Mẫu giới hạn ở DIABETE4 = 1 hoặc 3. Các tỷ lệ mô tả nhóm được quan sát và phụ thuộc phạm vi chọn mẫu.

## Phân hoạch cố định

| Tập | Số dòng | Nhãn 0 | Nhãn 1 | Tỷ lệ nhãn 1 |
| --- | ---: | ---: | ---: | ---: |
| Training | 309.353 | 263.287 | 46.066 | 14,89% |
| Validation | 66.290 | 56.419 | 9.871 | 14,89% |
| Testing | 66.291 | 56.419 | 9.872 | 14,89% |

Phân tầng theo nhãn với tỷ lệ mục tiêu 70/15/15, random_state = 42 ở cả hai lượt. Khóa _STATE + SEQNO duy nhất trong danh sách phân chia. Các giai đoạn sau ghép theo khóa để dùng đúng tập. Training và Testing có 1.489 bộ 16 đặc trưng trùng, tương ứng 2.974 dòng Training và 1.731 dòng Testing. Giữ các bản ghi của người khảo sát khác nhau. Phép chia theo nhóm bộ đặc trưng có thể dùng trong thực nghiệm độ nhạy riêng. [Phân hoạch](../data/interim/split_assignments.csv) · [Cấu hình](../data/interim/split_config.json) · [Bộ đặc trưng trùng giữa các tập](../results/tables/04_eda/cross_split_feature_overlap.csv)

## Phân bố đơn biến

| Đặc trưng | Có quan sát | Trung bình | Trung vị | Độ lệch chuẩn | Độ lệch phân phối | Mode | Thiếu | Ngoài IQR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BMI (kg/m²) | 280.530 | 28,48 | 27,41 | 6,54 | 1,43 | 26.63 | 9,32% | 9.262 |
| PHYSHLTH (ngày / 30 ngày) | 302.056 | 4,55 | 0,00 | 8,88 | 2,10 | 0.0 | 2,36% | 43.560 |
| MENTHLTH (ngày / 30 ngày) | 303.947 | 4,37 | 0,00 | 8,31 | 2,13 | 0.0 | 1,75% | 41.681 |

Các giá trị gắn cờ IQR vẫn được giữ. Hai biến số ngày có mode bằng 0 và lệch phải, thể hiện nhiều câu trả lời 0 ngày cùng một nhóm ghi nhận số ngày cao. Xem thêm min, max, tứ phân vị và ngưỡng IQR trong bảng. [Thống kê định lượng](../results/tables/04_eda/descriptive_statistics.csv) · [IQR](../results/tables/04_eda/numeric_iqr_training.csv) · [Histogram và boxplot](../results/figures/04_eda/univariate/numeric_distributions.png)

Nhóm hợp lệ phổ biến nhất trong từng biến phân loại hoặc thứ bậc, với mẫu số là toàn bộ Training.

| Biến | Nhóm | Số dòng | Tỷ lệ trên Training |
| --- | --- | ---: | ---: |
| CHCKDNY2 | Không | 292.374 | 94,51% |
| CHECKUP1 | Dưới 1 năm | 249.542 | 80,67% |
| CVDINFR4 | Không | 289.520 | 93,59% |
| DRNKANY6 | Có | 143.250 | 46,31% |
| EDUCA | ĐH từ 4 năm | 130.262 | 42,11% |
| EXERANY2 | Có | 237.405 | 76,74% |
| GENHLTH | Tốt | 104.948 | 33,92% |
| INCOME3 | 50–dưới 75 nghìn USD | 41.099 | 13,29% |
| MEDCOST1 | Không | 279.517 | 90,36% |
| PRIMINS2 | Qua chủ lao động/công đoàn | 105.906 | 34,23% |
| SMOKE100 | Không | 175.471 | 56,72% |
| _AGEG5YR | 65–69 tuổi | 31.980 | 10,34% |
| _SEX | Nữ | 160.946 | 52,03% |

[Bảng tần suất 13 đặc trưng](../results/tables/04_eda/categorical_distributions.csv)

## Kết quả theo nhãn và phân tầng

### BMI và nhóm nhãn

Trung vị BMI nhãn 0 là 26.96 kg/m² (n=238.369), nhãn 1 là 30.39 kg/m² (n=42.161). 18,5–<25: 7,70% (6.394/83.039); 30–<99,99: 23,70% (22.085/93.177).

**Ý nghĩa.** Phân bố BMI khác nhau giữa hai nhãn. **Giới hạn.** BMI có ô thiếu và các nhóm tuổi khác nhau. **Thực nghiệm tiếp theo.** Đánh giá BMI liên tục và quan hệ phi tuyến trên Training. [numeric_by_target](../results/tables/04_eda/numeric_by_target.csv) · [bivariate_analysis](../results/tables/04_eda/bivariate_analysis.csv) · [Biểu đồ](../results/figures/04_eda/health/BMI.png)

### Tuổi và BMI khi phân tầng

So sánh BMI 25–<30 với 30–<99,99 trong từng tầng tuổi. 45–49 tuổi: 7,55% (470/6.228) lên 18,61% (1.331/7.153) (chênh 11.06 điểm phần trăm); 65–69 tuổi: 18,94% (2.067/10.914) lên 33,78% (3.511/10.393) (chênh 14.84 điểm phần trăm).

**Ý nghĩa.** Tỷ lệ thay đổi khi xét đồng thời nhóm tuổi và BMI. **Giới hạn.** Phân tầng chưa điều chỉnh đầy đủ yếu tố gây nhiễu. **Thực nghiệm tiếp theo.** So sánh mô hình cơ sở với mô hình cho phép tương tác tuổi–BMI. [multivariate_analysis](../results/tables/04_eda/multivariate_analysis.csv) · [Biểu đồ](../results/figures/04_eda/multivariate/bmi_age.png)

### BMI và vận động

Trong nhóm 30–<99,99, Có: 19,73% (12.829/65.019); Không: 32,89% (9.185/27.925).

**Ý nghĩa.** Minh họa khác biệt trong một tầng có đặc trưng chung. **Giới hạn.** Vận động có thể thay đổi sau khi biết tình trạng bệnh. **Thực nghiệm tiếp theo.** So sánh thêm các tầng có đủ quan sát và kiểm tra độ nhạy trên Training. [multivariate_analysis](../results/tables/04_eda/multivariate_analysis.csv) · [Biểu đồ](../results/figures/04_eda/multivariate/bmi_activity.png)

### Tuổi và giới tính ghi nhận

Trong nhóm 75–79 tuổi, Nam: 28,13% (3.162/11.240); Nữ: 22,05% (3.036/13.771).

**Ý nghĩa.** Minh họa khác biệt trong một tầng có đặc trưng chung. **Giới hạn.** So sánh này chỉ xét một tầng tuổi; thành phần nhóm có thể còn khác. **Thực nghiệm tiếp theo.** So sánh thêm các tầng có đủ quan sát và kiểm tra độ nhạy trên Training. [multivariate_analysis](../results/tables/04_eda/multivariate_analysis.csv) · [Biểu đồ](../results/figures/04_eda/multivariate/age_sex.png)

### BMI và sức khỏe tổng quát

Trong nhóm 30–<99,99, Tốt: 23,00% (8.575/37.289); Kém: 48,06% (2.818/5.864).

**Ý nghĩa.** Minh họa khác biệt trong một tầng có đặc trưng chung. **Giới hạn.** Sức khỏe tự đánh giá có thể phản ánh tình trạng bệnh hiện có. **Thực nghiệm tiếp theo.** So sánh thêm các tầng có đủ quan sát và kiểm tra độ nhạy trên Training. [multivariate_analysis](../results/tables/04_eda/multivariate_analysis.csv) · [Biểu đồ](../results/figures/04_eda/multivariate/bmi_health.png)

### Thu nhập và rào cản chi phí

Trong nhóm 10–dưới 15 nghìn USD, Có: 21,15% (242/1.144); Không: 26,52% (1.531/5.773).

**Ý nghĩa.** Minh họa khác biệt trong một tầng có đặc trưng chung. **Giới hạn.** Phân tích dùng dòng có cả hai câu trả lời; thu nhập thiếu có chọn lọc. **Thực nghiệm tiếp theo.** So sánh thêm các tầng có đủ quan sát và kiểm tra độ nhạy trên Training. [multivariate_analysis](../results/tables/04_eda/multivariate_analysis.csv) · [Biểu đồ](../results/figures/04_eda/multivariate/income_cost.png)

### Sức khỏe tổng quát

Xuất sắc: 3,25% (1.438/44.266); Kém: 37,18% (5.480/14.741).

**Ý nghĩa.** Thang tự đánh giá phân tách các nhóm mô tả. **Giới hạn.** Mức sức khỏe có thể phản ánh bệnh hiện có. **Thực nghiệm tiếp theo.** Kiểm tra độ nhạy khi có và khi thiếu nhóm chỉ số chủ quan. [bivariate_analysis](../results/tables/04_eda/bivariate_analysis.csv) · [Biểu đồ](../results/figures/04_eda/health/GENHLTH.png)

### Bệnh đồng mắc

Bệnh thận — Có: 41,90% (6.638/15.844); Không: 13,37% (39.093/292.374). Nhồi máu cơ tim — Có: 36,96% (6.611/17.885); Không: 13,45% (38.933/289.520).

**Ý nghĩa.** Tỷ lệ khác theo tiền sử bệnh. **Giới hạn.** Thứ tự xuất hiện bệnh chưa xác định. **Thực nghiệm tiếp theo.** Chạy đối chiếu mô hình có và không có biến đồng mắc. [bivariate_analysis](../results/tables/04_eda/bivariate_analysis.csv) · [Biểu đồ](../results/figures/04_eda/medical_history/CHCKDNY2.png)

### Vận động ngoài công việc

Có: 12,02% (28.546/237.405); Không: 24,38% (17.336/71.104).

**Ý nghĩa.** Hai nhóm vận động có phân bố nhãn khác nhau. **Giới hạn.** Vận động tự khai và có thể thay đổi sau chẩn đoán. **Thực nghiệm tiếp theo.** Kiểm tra liên hệ theo tuổi và BMI. [bivariate_analysis](../results/tables/04_eda/bivariate_analysis.csv) · [Biểu đồ](../results/figures/04_eda/lifestyle/EXERANY2.png)

### Tiếp cận chăm sóc

Dưới 1 năm: 17,48% (43.610/249.542); Chưa từng khám: 3,76% (71/1.889).

**Ý nghĩa.** Tỷ lệ phản ánh bối cảnh sử dụng dịch vụ. **Giới hạn.** Khả năng được chẩn đoán và chăm sóc sau chẩn đoán có thể ảnh hưởng. **Thực nghiệm tiếp theo.** Thử bỏ nhóm tiếp cận y tế để đánh giá độ nhạy. [bivariate_analysis](../results/tables/04_eda/bivariate_analysis.csv) · [Biểu đồ](../results/figures/04_eda/healthcare/CHECKUP1.png)

### Thiếu dữ liệu

INCOME3: 19,03% (58.869/309.353); DRNKANY6: 9,59% (29.669/309.353); BMI: 9,32% (28.823/309.353); PRIMINS2: 4,07% (12.597/309.353). INCOME3 theo nhãn 0 và 1 lần lượt là 19,08% và 18,75%.

**Ý nghĩa.** Cần cân nhắc cách biểu diễn dữ liệu thiếu theo từng biến. **Giới hạn.** Ô thiếu có nhiều nguồn và khác biệt theo nhãn chỉ mang tính mô tả. **Thực nghiệm tiếp theo.** So sánh nhóm Không rõ, điền đơn giản và chỉ báo thiếu trên Training. [missing_analysis](../results/tables/04_eda/missing_analysis.csv) · [missing_patterns](../results/tables/04_eda/missing_patterns.csv) · [Biểu đồ](../results/figures/04_eda/missing_values/missing_by_label.png)

### Lệch nhãn

Nhãn 1 chiếm 14,89% (46.066/309.353).

**Ý nghĩa.** Chỉ số đánh giá cần thể hiện hiệu năng trên lớp thiểu số. **Giới hạn.** Tỷ lệ chỉ mô tả mẫu Training trong phạm vi nghiên cứu. **Thực nghiệm tiếp theo.** So sánh với baseline và báo cáo precision, recall, F1 và PR-AUC. [target_distribution](../results/tables/04_eda/target_distribution.csv) · [Biểu đồ](../results/figures/04_eda/overview/target_distribution.png)

Xem đủ 16 so sánh hai biến và 5 phân tích phân tầng. Mẫu số mỗi nhóm là số bản ghi thuộc nhóm. Nhóm có n < 50 được gắn cờ. [Hai biến](../results/tables/04_eda/bivariate_analysis.csv) · [Đa biến](../results/tables/04_eda/multivariate_analysis.csv)

## Độ lớn liên hệ

- **Spearman ρ** giữa GENHLTH và PHYSHLTH là 0,445 (n=301.443).
- **Tỷ số tương quan η** giữa PHYSHLTH và EXERANY2 là 0,243 (n=301.342).
- **Cramér’s V hiệu chỉnh** giữa PRIMINS2 và MEDCOST1 là 0,311 (n=295.892).
- **Tương quan hạng nhị phân với nhãn** cao nhất theo trị tuyệt đối ở BMI, 0,316 (n=280.530).
- **Cramér’s V hiệu chỉnh với nhãn** cao nhất theo trị tuyệt đối ở GENHLTH, 0,267 (n=308.516).

Các kết quả đo trên cặp có đủ giá trị. Mỗi thước đo có cách diễn giải riêng. Hiệu năng dự báo cần được kiểm tra bằng thực nghiệm. [120 cặp đặc trưng](../results/tables/04_eda/feature_pair_associations.csv) · [16 liên hệ với nhãn](../results/tables/04_eda/feature_associations.csv) · [Heatmap Spearman](../results/figures/04_eda/associations/spearman.png) · [Heatmap Cramér’s V](../results/figures/04_eda/associations/cramers_v.png)

## Dữ liệu thiếu và hướng thử nghiệm

Có 207.778/309.353 dòng đủ cả 16 đặc trưng. Mẫu đồng thiếu thường gặp nhất trong các dòng thiếu nhiều cột là **BMI + SMOKE100 + DRNKANY6 + INCOME3**, với 6.599 dòng. Tỷ lệ thiếu theo nhãn giúp xác định các biến cần thử cả cách biểu diễn nhóm Không rõ và chỉ báo thiếu. Quy tắc học tham số dùng Training, sau đó áp dụng đồng nhất cho Validation và Testing. [Thiếu theo dòng](../results/tables/04_eda/missing_per_record.csv) · [Mẫu đồng thiếu](../results/tables/04_eda/missing_patterns.csv) · [Đề xuất cho từng đặc trưng](../results/tables/04_eda/preprocessing_recommendations.csv)

## Bảng và hình cho Chương 2

- Mẫu phân tích và mất cân bằng nhãn gồm [bảng chia tập](../results/tables/04_eda/split_summary.csv) và [hình phân bố nhãn](../results/figures/04_eda/overview/target_distribution.png).
- Phân bố đặc trưng gồm [bảng định lượng](../results/tables/04_eda/descriptive_statistics.csv), [bảng phân loại](../results/tables/04_eda/categorical_distributions.csv) và [phân bố BMI, thể chất, tinh thần](../results/figures/04_eda/univariate/numeric_distributions.png).
- Phân tích theo nhãn gồm [bảng tỷ lệ từng nhóm](../results/tables/04_eda/bivariate_analysis.csv), [sức khỏe tổng quát](../results/figures/04_eda/health/GENHLTH.png), [bệnh thận](../results/figures/04_eda/medical_history/CHCKDNY2.png) và [vận động](../results/figures/04_eda/lifestyle/EXERANY2.png).
- Phân tầng và dữ liệu thiếu gồm [BMI × tuổi](../results/figures/04_eda/multivariate/bmi_age.png), [thu nhập × rào cản chi phí](../results/figures/04_eda/multivariate/income_cost.png) và [thiếu theo nhãn](../results/figures/04_eda/missing_values/missing_by_label.png).

[Kiểm tra SHA-256 đầu vào](../results/tables/04_eda/input_integrity.csv)

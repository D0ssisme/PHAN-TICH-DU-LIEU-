# Nhật ký sử dụng AI

| Ngày | Công cụ | Phạm vi hỗ trợ | Cách kiểm chứng |
| --- | --- | --- | --- |
| 2026-11-27 | Codex | Sắp xếp project, thiết lập Python và kernel. Viết và chạy notebook khảo sát, đọc Codebook và Excel, xuất bảng, biểu đồ, Data Card và từ điển. | Kiểm SHA-256 trước và sau di chuyển. Chạy notebook trên CSV cục bộ và đối chiếu kết quả xuất với dữ liệu và tài liệu tham chiếu. |

Nhóm chịu trách nhiệm rà soát diễn giải, lựa chọn biến và các quyết định ở giai đoạn sau.

## 2026-11-27 — Data Selection

Codex hỗ trợ đọc tài liệu giai đoạn 2, kiểm tra Codebook, ghi quyết định chọn và loại biến, tạo notebook, bảng, biểu đồ và tệp trung gian. Đã đối chiếu phân bố DIABETE4 với kết quả giai đoạn 2, kiểm tra khóa ghép và so sánh giá trị CSV trung gian sau khi đọc lại với từng ô gốc tương ứng. SHA‑256 của Raw CSV khớp với mã đã ghi nhận ở Setup Project. Nhóm duyệt giả định về khả năng thu thập, rủi ro biến liên quan chăm sóc sau chẩn đoán và quy tắc làm sạch dự kiến.

## 2026-11-27 — Data Cleaning

Codex hỗ trợ đối chiếu Codebook, xây dựng module và notebook dùng chung quy tắc, ghi số ô đổi theo mã và kiểm tra lại khóa, cột nhãn, miền và CSV xuất ra. Notebook xác minh 441.934 dòng × 23 cột. Đối chiếu SHA-256 xác nhận Raw Data và tệp Data Selection giữ nguyên. [Bảng kiểm tra](../results/tables/03_data_cleaning/input_integrity.csv)

## 2026-11-27 — Exploratory Data Analysis

Codex hỗ trợ tạo và chạy notebook EDA, lưu phân hoạch phân tầng 70/15/15 với random_state = 42, kiểm tra khóa ghép và bộ đặc trưng trùng giữa các tập, tổng hợp bảng, hình và phát hiện từ 309.353 dòng Training. Đối chiếu SHA-256 xác nhận các tệp đầu vào của giai đoạn trước giữ nguyên. Các đề xuất tiền xử lý là giả thuyết thực nghiệm ở giai đoạn sau. [Tổng hợp EDA](eda_summary.md)

## 2026-11-27 — Data Preprocessing

Codex hỗ trợ ghép phân hoạch cố định, xây dựng module và notebook dùng chung quy tắc, kiểm tra pipeline và RandomOverSampler trên Training, xuất tệp và tài liệu. Đã đối chiếu 17 SHA‑256 và thực hiện 45 kiểm tra. Pipeline phân loại được chuẩn bị ở dạng chưa fit. [Kết quả](../results/tables/05_preprocessing/data_leakage_checks.csv)

## 2026-11-27 — Model Training

Codex hỗ trợ xây dựng notebook và module huấn luyện, chạy CV, GridSearchCV và so sánh ứng viên trên Validation, khóa ngưỡng, lưu mô hình và kiểm tra rò rỉ. Đã ghi 90 kết quả fold, 25 mục kiểm tra và xác minh 35 SHA‑256 đầu vào. [Danh mục thực nghiệm](../results/tables/06_model_training/experiment_manifest.csv)

## Giai đoạn 8 — Model Evaluation

Codex hỗ trợ xây dựng và chạy notebook, đối chiếu 5 pipeline, tính chỉ số và bootstrap, phân tích lỗi, tái sử dụng Ablation và độ nhạy, tạo hồ sơ What-if, giải thích bằng MDI/Permutation/SHAP, xác minh ba DOI và tổng hợp tài liệu. Đã kiểm tra 38 mục và 77 SHA-256 đầu vào. [Danh mục phân tích](../results/tables/07_model_evaluation/experiment_manifest.csv)

## 2026-11-28 — Dashboard & Application

Codex hỗ trợ triển khai Streamlit và Plotly, tích hợp các bảng kết quả đã lưu và kiểm tra pipeline Random Forest trước suy luận. Đã kiểm tra năm màn hình, thay giao thức ngưỡng trong phần đánh giá, mô phỏng hồ sơ với ô thiếu, và đối chiếu điểm hồ sơ giả định với kết quả Giai đoạn 8. Dashboard dùng ngưỡng đã khóa và các tệp dữ liệu, pipeline đã có.


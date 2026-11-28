# Phân tích các chỉ số sức khỏe và phân loại nguy cơ mắc bệnh đái tháo đường bằng học máy

Đồ án môn Phân tích dữ liệu tại Đại học Sài Gòn, giảng viên Phan Thành Huấn, nhóm 2 thành viên. Dữ liệu BRFSS 2024 hỗ trợ phân loại tình trạng đã được thông báo mắc đái tháo đường qua tự khai báo.

## Nguồn và bố cục

Tệp đầu vào là `data/raw/brfss_survey_data_2024.csv`. Tệp XPT cùng thư mục phục vụ đối chiếu. Hai tệp tham chiếu nằm trong `docs/references/`. [Nguồn tải Kaggle](https://www.kaggle.com/datasets/rudritarahman/cdc-brfss-survey-data-2024) · [Nguồn chính thức CDC](https://www.cdc.gov/brfss/annual_data/annual_2024.html)

- `notebooks/` chứa notebook khảo sát có thể chạy lại.
- `docs/` chứa Data Card, từ điển, nhật ký và tài liệu tra cứu.
- `results/` chứa bảng, biểu đồ và thư mục dành cho chỉ số đánh giá.
- `data/interim/`, `data/processed/`, `src/`, `models/`, `app/` và `report/` dành cho các giai đoạn sau.

## Chạy bằng VS Code hoặc Jupyter

Dùng Python 3.12. Nếu máy đã có môi trường `.venv` của project thì dùng trực tiếp. Trên máy mới, mở PowerShell tại thư mục project và chạy:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m ipykernel install --sys-prefix --name daptdl --display-name "Python (DAPTDL)"
```

Mở `notebooks/01_data_understanding.ipynb`, chọn `Python (DAPTDL)` hoặc trình thông dịch `.venv\Scripts\python.exe`, rồi chọn **Run All**. Có thể chạy từ terminal:

```powershell
.\.venv\Scripts\python.exe -m nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=600 notebooks/01_data_understanding.ipynb
```

Notebook ghi bảng và ảnh vào các thư mục `01_data_understanding` dưới `results/`. Xem [Data Card](docs/data_card.md) và [Từ điển dữ liệu](docs/data_dictionary.md) để đọc kết quả và giới hạn khảo sát.

## Giai đoạn 4 — Data Cleaning

Mở [03_data_cleaning.ipynb](notebooks/03_data_cleaning.ipynb), chọn kernel **Python (DAPTDL)** rồi chọn **Run All**. Notebook dùng chung [module quy tắc](src/data_cleaning.py), đọc **data/interim/brfss_2024_selected.csv** và xuất [brfss_2024_cleaned.csv](data/interim/brfss_2024_cleaned.csv). Khi nạp CSV cho EDA, giữ SEQNO dạng chuỗi và đọc BMI theo kg/m². Nhãn, khóa và trường thiết kế khảo sát có vai trò riêng với đặc trưng.

[Bảng quy tắc](results/tables/03_data_cleaning/cleaning_rules.csv) · [So sánh trước và sau](results/tables/03_data_cleaning/dataset_before_after.csv) · [Vấn đề còn lại](results/tables/03_data_cleaning/remaining_quality_issues.csv)

## Giai đoạn 5 — EDA và phân hoạch cố định

Chạy [04_eda.ipynb](notebooks/04_eda.ipynb) với kernel **Python (DAPTDL)**. Notebook đọc tập đã làm sạch và phân tích Training bằng thống kê không trọng số. Validation và Testing dùng cho kiểm tra phân hoạch, phân bố nhãn và đối chiếu bộ đặc trưng trùng giữa các tập.

Các giai đoạn tiếp theo ghép theo _STATE và SEQNO với [split_assignments.csv](data/interim/split_assignments.csv). Giữ SEQNO và _STATE dạng chuỗi khi đọc hai CSV. Dùng cùng [split_config.json](data/interim/split_config.json) để kiểm tra SHA-256 của tệp đầu vào và danh sách phân hoạch. Phân tầng 70/15/15 dùng random_state = 42 ở hai lượt.

[Tổng hợp EDA và tài liệu Chương 2](docs/eda_summary.md)

## Giai đoạn 6 — Data Preprocessing

Chạy [05_preprocessing.ipynb](notebooks/05_preprocessing.ipynb) với kernel **Python (DAPTDL)**. Notebook tái sử dụng phân hoạch lưu theo khóa khảo sát, xuất ba CSV cơ sở và ba CSV metadata vào **data/processed/**, kèm cấu hình kiểm tra thứ tự và SHA‑256.

Cho cross-validation, tạo pipeline mới từ [src/preprocessing.py](src/preprocessing.py) để tham số được học riêng trong từng fold. Preprocessor đã fit tại **models/preprocessing/** phục vụ kiểm tra kỹ thuật. [Tổng hợp kết quả và hướng thực nghiệm](docs/preprocessing_summary.md)

## Giai đoạn 7 — Model Training

Chạy [06_model_training.ipynb](notebooks/06_model_training.ipynb) bằng kernel **Python (DAPTDL)**. Pipeline dùng dữ liệu cơ sở ở data/processed. Cache CV được xác minh theo SHA-256 và môi trường để có thể dùng lại kết quả trong lần chạy sau. [Module huấn luyện](src/model_training.py) · [Tổng hợp cho báo cáo](docs/model_training_summary.md)

Mô hình và ngưỡng được khóa tại [selected_model.json](models/trained/selected_model.json). Giai đoạn đánh giá sẽ dùng pipeline này và tệp Testing đã khóa.

## Giai đoạn 8 — Đánh giá mô hình

Mở [07_model_evaluation.ipynb](notebooks/07_model_evaluation.ipynb) bằng kernel **Python (DAPTDL)**. Notebook dùng [module đánh giá](src/model_evaluation.py) và đọc pipeline đã khóa. SHAP 0.54.1 được thêm vào requirements. Các dự đoán có mã ẩn danh. Tệp đối chiếu khóa nằm ở thư mục kết quả dự đoán, dùng nội bộ.

[Tổng hợp đánh giá, lỗi, giải thích và hướng thiết kế Dashboard](docs/model_evaluation_summary.md)

## Giai đoạn 9 — Dashboard Streamlit

Từ thư mục gốc của project, dùng môi trường hiện có:

~~~powershell
.\.venv\Scripts\python.exe -m streamlit run app/app.py
~~~

Nếu đã kích hoạt môi trường thì chạy **streamlit run app/app.py**. Mở http://127.0.0.1:8501 sau khi Streamlit báo đã sẵn sàng. Nếu cài lại môi trường, dùng các phiên bản trong [requirements.txt](requirements.txt).

- **Tổng quan** hiển thị AP, ROC-AUC, Recall, F1, kết quả năm mô hình và ma trận nhầm lẫn của Random Forest.
- **Khám phá dữ liệu** xem phân bố và tỷ lệ nhãn theo nhóm cho 16 đặc trưng trên Training.
- **Đánh giá mô hình** xem kết quả Testing đã lưu theo hai giao thức ngưỡng và đối chiếu tỷ lệ lỗi theo nhóm.
- **Giải thích mô hình** xem SHAP, Permutation Importance, MDI và các kịch bản What-if từ Giai đoạn 8.
- **Mô phỏng hồ sơ** chỉnh 16 trường của hồ sơ giả định. Ứng dụng kiểm tra SHA‑256 và dùng pipeline Random Forest cùng ngưỡng chính xác trong [selected_model.json](models/trained/selected_model.json).

Các màn hình số liệu đọc bảng tổng hợp đã lưu. Màn hình mô phỏng gọi predict_proba trên hồ sơ giả định, với ô thiếu đi qua pipeline đã lưu. Khóa khảo sát và tệp đối chiếu nội bộ nằm ngoài luồng ứng dụng. Nhãn 1 ghi nhận tiền sử chẩn đoán theo tự khai báo. Điểm mô hình phục vụ minh họa đồ án và chưa có kiểm chứng lâm sàng hay xác thực trên người Việt Nam.


## Bản chia sẻ trên GitHub

Bản Git giữ mã nguồn, pipeline đã lưu, bảng tổng hợp và hình minh chứng. Dữ liệu BRFSS cục bộ, dự đoán theo bản ghi và khóa đối chiếu nằm ngoài bản chia sẻ. Đọc [nguồn dữ liệu](docs/references_verified.md#nguồn-dữ-liệu-và-mã-khảo-sát) khi cần tái tạo dữ liệu đầu vào.

Notebook [khảo sát dùng để chia sẻ](notebooks/01_data_understanding_public.ipynb) giữ mã phân tích và bỏ phần hiển thị bản ghi nguồn. Các đường dẫn đến notebook đã thực thi và tệp dữ liệu trong hồ sơ kiểm toán trỏ đến bản làm việc cục bộ. Dashboard dùng các bảng tổng hợp và pipeline ngay trong bản chia sẻ.

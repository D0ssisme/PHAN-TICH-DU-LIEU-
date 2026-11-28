
# Tài liệu tham khảo đã xác minh

Ba bài nghiên cứu dưới đây xuất hiện trong [bảng đối chiếu của Giai đoạn 8](../results/tables/07_model_evaluation/related_studies_comparison.csv). Thứ tự tác giả, năm, tên tạp chí, số bài hoặc trang và DOI được đối chiếu với bản gốc. Các mục bên dưới dùng kiểu chữ và cách trình bày APA 7th.

## Bài nghiên cứu

- Barua, S., Jabran, S., Rodgers, C., & Fong, A. (2026). Quantifying behavioral contributions to diabetes risk using an explainable multiclass machine learning framework with BRFSS 2024. *Discover Public Health, 23*, Article 1676. [https://doi.org/10.1186/s12982-026-03175-4](https://doi.org/10.1186/s12982-026-03175-4)
- Kung, W.-M., Yeh, H. C., Huang, A. P.-H., Islam, M. M., Wu, C.-C., & Wang, Y.-C. (2026). Machine learning with social determinants of health for cross-sectional diabetes classification: Development and temporal validation. *International Journal of Medical Sciences, 23*(11), 3323–3335. [https://doi.org/10.7150/ijms.137605](https://doi.org/10.7150/ijms.137605)
- Muhammad, M. A., Sani, J., & Ahmed, M. M. (2025). Exploring explainable machine learning for predicting and interpreting self-reported diabetes among Tennessee adults: Insights from the 2023 Behavioral Risk Factor Surveillance System (BRFSS). *Journal of Primary Care & Community Health, 16*, Article 21501319251400546. [https://doi.org/10.1177/21501319251400546](https://doi.org/10.1177/21501319251400546)

| Trích dẫn trong bài | Dữ liệu và cách dùng |
| --- | --- |
| (Barua et al., 2026) | BRFSS 2024, 453.241 người. Đối chiếu cách phân loại ba nhóm và tổng hợp SHAP. |
| (Kung et al., 2026) | 179.752 người trong BRFSS 2023 và 161.092 người trong BRFSS 2024. Đối chiếu kiểm định theo thời gian, biến xã hội và sử dụng trọng số. |
| (Muhammad et al., 2025) | 5.634 người ở Tennessee, BRFSS 2023. Đối chiếu nhãn tự khai, cấu hình mất cân bằng và cách gộp thai kỳ hoặc tiền đái tháo đường. |

So sánh phương pháp theo năm, phạm vi mẫu, định nghĩa nhãn và cách tính chỉ số. AP của đồ án là average precision theo bước tăng recall. Giữ nguyên cách gọi PR-AUC khi thuật lại chỉ số do bài khác công bố.

## Nguồn dữ liệu và mã khảo sát

- Centers for Disease Control and Prevention. (2025). *2024 BRFSS survey data and documentation* [Data set and documentation]. [Trang phát hành chính thức](https://www.cdc.gov/brfss/annual_data/annual_2024.html)
- Centers for Disease Control and Prevention. (2025). *LLCP 2024: Codebook report* [Codebook]. [Codebook CDC](https://www.cdc.gov/brfss/annual_data/2024/zip/codebook24_llcp-v2-508.zip)
- Rahman, R. (n.d.). *CDC - BRFSS Survey Data 2024* [Data set]. Kaggle. [Trang tải bản CSV](https://www.kaggle.com/datasets/rudritarahman/cdc-brfss-survey-data-2024)

Năm 2024 là năm khảo sát, còn CDC ghi bản phát hành công khai vào tháng 8 năm 2025. Trích dẫn nguồn CDC và nguồn tải Kaggle khi trình bày xuất xứ tệp sử dụng. Tệp cục bộ có 301 cột, trong khi mô tả trên trang CDC ghi 345 biến cho bản SAS Transport trên trang đó. Phân biệt số cột đã kiểm kê của bản dùng trong project với con số được CDC mô tả.


# Minh chứng và kiểm thử Dashboard

Dashboard BRFSS 2024 chạy với Python 3.12, Streamlit và Plotly. Cổng kiểm tra là 8502 trên loopback. Tám ảnh bên dưới được chụp bằng Edge headless qua Playwright từ phiên ứng dụng đang chạy, với dữ liệu tổng hợp và pipeline đã khóa của project.

| Ảnh | Trạng thái hiển thị |
| --- | --- |
| [01 Tổng quan](../results/figures/08_dashboard/01_tong_quan.png) | 66.291 Testing, AP Random Forest 0,4171, ma trận nhầm lẫn |
| [02 Khám phá dữ liệu](../results/figures/08_dashboard/02_kham_pha_du_lieu.png) | Các nhóm BMI và tỷ lệ nhãn 1 trên Training |
| [03 Đánh giá, ngưỡng khóa](../results/figures/08_dashboard/03_danh_gia_nguong_khoa.png) | Recall 58,37%, F1 0,4592 |
| [04 Đánh giá, ngưỡng mặc định](../results/figures/08_dashboard/04_danh_gia_nguong_mac_dinh.png) | Recall 6,68%, F1 0,1205 |
| [05 Giải thích mô hình](../results/figures/08_dashboard/05_giai_thich_mo_hinh.png) | SHAP tổng hợp theo 16 đặc trưng gốc |
| [06 Form mô phỏng](../results/figures/08_dashboard/06_form_mo_phong.png) | 16 trường và hồ sơ giả định W01 |
| [07 Kết quả mô phỏng](../results/figures/08_dashboard/07_ket_qua_mo_phong.png) | W01 có điểm 0,0678 và nhãn mô hình 0 |
| [08 What-if](../results/figures/08_dashboard/08_what_if.png) | Kịch bản BMI, điểm mô hình và mốc ngưỡng khóa |

[Bảng kết quả kiểm thử Dashboard](../results/tables/08_dashboard/dashboard_test_results.csv) gồm kiểm tra ảnh, giao thức ngưỡng, mô phỏng, trường thiếu và miền đầu vào. Kiểm tra What-if lặp lại 21 hồ sơ có sẵn để đối chiếu điểm và nhãn. Dashboard dùng ngưỡng chính xác 0,2362812174019289, hiển thị phiên bản làm tròn cho người đọc. Các ảnh chỉ thể hiện nhóm và hồ sơ giả định, không chứa khóa khảo sát. Điểm mô hình phản ánh nhãn tự khai báo của đồ án.

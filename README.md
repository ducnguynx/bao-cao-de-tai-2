# Báo cáo Nhóm 7 · Đề tài 2 — EE6448 (Thu hoạch năng lượng và biến đổi)

**Nhóm thực hiện:** Nhóm 7 — Nguyễn Anh Đức (`20252375M`) & Trần Ái Quốc (`20261008M`)  
**Chủ đề:** Thiết bị lưu trữ cho hệ thu hoạch năng lượng: pin màng mỏng, Li-ion, siêu tụ, pin nhiên liệu; mô hình tự xả, tuổi thọ chu kỳ; chọn lưu trữ cho một tải cụ thể.  
**Học phần:** EE6448 — Trường Điện - Điện tử (SEEE), Đại học Bách khoa Hà Nội (HUST).

## Cấu trúc thư mục

- `slides/main.tex` — Mã nguồn LaTeX Beamer (tỉ lệ 16:9, 15 slide nội dung + trang bìa + tài liệu tham khảo = 17 slide tổng cộng, dùng font Noto Sans hỗ trợ tiếng Việt đầy đủ).
- `slides/main.pdf` — File slide PDF đã biên dịch sẵn, kiểm tra trực quan toàn bộ 17 trang.
- `slides/figures/` — 5 biểu đồ vector PDF chất lượng cao xuất trực tiếp từ mô phỏng Python:
  - `fig1_ragone.pdf`: Biểu đồ Ragone định lượng các công nghệ lưu trữ & bộ thu hoạch năng lượng.
  - `fig2_self_discharge.pdf`: Mô phỏng tự xả 72 giờ theo mô hình 3 nhánh Zubieta–Bonert & Ricketts–Ton-That.
  - `fig3_aging_lifecycle.pdf`: Mô phỏng tuổi thọ chu kỳ (Wöhler/DoD) & lão hóa lịch (Arrhenius–Eyring / SEI).
  - `fig4_weekly_eno_sim.pdf`: Mô phỏng vận hành ENO 7 ngày (168 giờ) có chu kỳ 62 giờ tối cuối tuần.
  - `fig5_tx_burst_transient.pdf`: Mô phỏng quá độ xung phát LoRa 28 mA / 60 ms & hiệu ứng ESR (Peak Shaving).
- `simulation/storage_simulation.py` — Mã nguồn Python tái lập toàn bộ tính toán ngân sách năng lượng, mô phỏng mạch và xuất biểu đồ.
- `simulation/simulation_results.txt` — Bảng số liệu định lượng xuất từ quá trình mô phỏng.
- `script_thuyet_trinh.md` — Kịch bản nói chi tiết cho 15 phút trình bày (theo từng slide, kèm mốc thời gian) và bộ 8 câu hỏi phản biện Q&A.

## Hướng dẫn biên dịch lại slide & chạy lại mô phỏng

1. Biên dịch lại slide bằng `xelatex` (chạy 2 lần để cập nhật số trang và tọa độ TikZ):
   ```bash
   cd slides
   xelatex main.tex
   xelatex main.tex
   ```
2. Chạy lại mô phỏng và tái tạo toàn bộ 5 biểu đồ:
   ```bash
   python3 simulation/storage_simulation.py
   ```

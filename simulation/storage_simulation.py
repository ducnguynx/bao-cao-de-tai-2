#!/usr/bin/env python3
"""
EE6448 - Thu hoạch năng lượng và biến đổi (HUST - SEEE)
Đề tài 2: Thiết bị lưu trữ cho hệ thu hoạch năng lượng
Mô phỏng định lượng:
  1. Biểu đồ Ragone định lượng (fig1_ragone.pdf)
  2. Mô hình tự xả & phân bố lại điện tích 3 nhánh Zubieta-Bonert + Ricketts-Ton-That (fig2_self_discharge.pdf)
  3. Mô hình tuổi thọ chu kỳ (Wöhler/DoD) và lão hóa lịch (Arrhenius-Eyring / SEI) (fig3_aging_lifecycle.pdf)
  4. Mô phỏng ENO 7 ngày (168 h) có chu kỳ cuối tuần 62 h tối cho nút cảm biến IAQ LoRaWAN (fig4_weekly_eno_sim.pdf)
  5. Mô phỏng quá độ xung phát LoRa TX 28 mA / 60 ms & hiệu ứng ESR (fig5_tx_burst_transient.pdf)
"""

import os
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyBboxPatch
from matplotlib.ticker import LogLocator, NullFormatter

# Cấu hình font hỗ trợ đầy đủ tiếng Việt
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Noto Sans", "DejaVu Sans", "Liberation Sans"],
    "axes.edgecolor": "#334155",
    "axes.linewidth": 0.9,
    "grid.color": "#CBD5E1",
    "grid.linestyle": "--",
    "grid.linewidth": 0.6,
    "figure.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.08,
    "pdf.fonttype": 42,  # TrueType embedding cho tiếng Việt sắc nét
    "ps.fonttype": 42,
})

# Bảng màu nhất quán với slide Beamer (HUST-inspired Navy / Teal / Crimson / Amber)
NAVY = "#0F2A4A"
TEAL = "#007A87"
CRIMSON = "#B81D24"
AMBER = "#D97706"
SLATE = "#475569"
GREEN = "#15803D"
PURPLE = "#6D28D9"
LIGHT_BG = "#F8FAFC"

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
FIG_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "slides", "figures"))
os.makedirs(FIG_DIR, exist_ok=True)
REPORT_PATH = os.path.join(SCRIPT_DIR, "simulation_results.txt")

log_lines = []
def log(msg=""):
    print(msg)
    log_lines.append(str(msg))


# ==============================================================================
# PHẦN 1: TÍNH TOÁN NGÂN SÁCH NĂNG LƯỢNG & ENO CHO TẢI CỤ THỂ
# ==============================================================================
def compute_case_study_budget():
    log("=" * 72)
    log("1. NGÂN SÁCH NĂNG LƯỢNG - NÚT CẢM BIẾN IAQ LORAWAN TRONG TÒA NHÀ")
    log("=" * 72)

    # Nguồn quang điện trong nhà: a-Si / DSSC 4x5 cm = 20 cm^2 @ 500 lux
    # Theo [B] Matiko & Beeby 2017 Bảng 2.9: a-Si @ 1000 lux ~ 34 uW/cm^2
    # => @ 500 lux ~ 17 uW/cm^2
    area_cm2 = 20.0
    p_dens_uW_cm2 = 17.0
    P_pv_uW = area_cm2 * p_dens_uW_cm2          # 340 uW
    eta_mppt = 0.80                             # TI BQ25570 MPPT efficiency
    P_in_uW = P_pv_uW * eta_mppt                # 272 uW hữu ích vào lưu trữ

    hours_light_weekday = 10.0                  # 08:00 - 18:00 (T2 - T6)
    E_harv_day_J = P_in_uW * 1e-6 * hours_light_weekday * 3600.0   # 9.792 J/ngày
    E_harv_week_J = 5.0 * E_harv_day_J                             # 48.96 J/tuần
    P_harv_avg_week_uW = E_harv_week_J / (7.0 * 86400.0) * 1e6     # 80.95 uW

    # Tải cụ thể ở V_dd = 3.0 V: STM32L0/nRF52840 + SHT40 + SX1262 (LoRa +14 dBm)
    V_dd = 3.0
    # Chu kỳ gửi gói: 5 phút = 300 s (288 gói/ngày)
    T_pkt = 300.0

    # Các trạng thái (Datasheet: SX1262, nRF52840, SHT40, TI BQ25570)
    I_sleep_uA = 2.0        # MCU 1.2 uA + SX1262 0.6 uA + SHT40 0.2 uA
    I_pmic_q_uA = 0.5       # BQ25570 I_Q = 488 nA
    I_idle_uA = I_sleep_uA + I_pmic_q_uA        # 2.5 uA
    P_sleep_uW = V_dd * I_idle_uA               # 7.5 uW

    I_sense_mA, t_sense_s = 3.5, 0.020          # 20 ms đo + xử lý
    I_tx_mA,    t_tx_s    = 28.0, 0.060         # 60 ms phát LoRa SF7 +14 dBm
    I_rx_mA,    t_rx_s    = 4.6, 0.030          # 30 ms cửa sổ thu RX1

    t_active_s = t_sense_s + t_tx_s + t_rx_s    # 0.110 s
    t_sleep_s = T_pkt - t_active_s              # 299.89 s

    E_sense_mJ = V_dd * I_sense_mA * t_sense_s  # 0.210 mJ
    E_tx_mJ    = V_dd * I_tx_mA    * t_tx_s     # 5.040 mJ
    E_rx_mJ    = V_dd * I_rx_mA    * t_rx_s     # 0.414 mJ
    E_active_mJ = E_sense_mJ + E_tx_mJ + E_rx_mJ
    E_sleep_mJ = P_sleep_uW * 1e-3 * t_sleep_s  # 2.249 mJ
    E_pkt_mJ = E_active_mJ + E_sleep_mJ         # 7.913 mJ

    P_load_avg_uW = E_pkt_mJ * 1e-3 / T_pkt * 1e6  # 26.38 uW
    I_load_avg_uA = P_load_avg_uW / V_dd            # 8.79 uA

    eta_buck = 0.88                             # Hiệu suất buck tích hợp BQ25570
    P_stor_draw_uW = P_load_avg_uW / eta_buck   # 29.97 uW rút từ lưu trữ

    E_load_day_J = P_stor_draw_uW * 1e-6 * 86400.0        # 2.59 J/ngày
    E_load_week_J = 7.0 * E_load_day_J                    # 18.13 J/tuần

    # Thời gian tối liên tục cuối tuần: 18:00 Thứ 6 -> 08:00 Thứ 2 = 62 giờ
    t_weekend_dark_h = 62.0
    E_weekend_J = P_stor_draw_uW * 1e-6 * t_weekend_dark_h * 3600.0  # 6.69 J
    margin_factor = 1.30
    E_req_J = E_weekend_J * margin_factor                            # 8.70 J

    log(f"PV (20 cm^2 @ 500 lux): P_PV = {P_pv_uW:.1f} uW, P_in (eta=80%) = {P_in_uW:.1f} uW")
    log(f"Năng lượng thu: {E_harv_day_J:.2f} J/ngày làm việc, {E_harv_week_J:.2f} J/tuần (TB = {P_harv_avg_week_uW:.2f} uW)")
    log(f"Năng lượng mỗi gói (T=300s): E_sense={E_sense_mJ:.3f} mJ, E_tx={E_tx_mJ:.3f} mJ, E_rx={E_rx_mJ:.3f} mJ, E_sleep={E_sleep_mJ:.3f} mJ")
    log(f"Tổng E_pkt = {E_pkt_mJ:.3f} mJ => P_load_avg = {P_load_avg_uW:.2f} uW (I_avg = {I_load_avg_uA:.2f} uA @ 3V)")
    log(f"Công suất rút từ lưu trữ (eta_buck=88%): P_stor = {P_stor_draw_uW:.2f} uW")
    log(f"Tiêu thụ ngày = {E_load_day_J:.2f} J/ngày, tuần = {E_load_week_J:.2f} J/tuần")
    log(f"Biên ENO tuần = E_thu / E_tải = {E_harv_week_J / E_load_week_J:.2f}x (>= 1 => ĐẠT ENO)")
    log(f"Tự chủ 62h cuối tuần: E_weekend = {E_weekend_J:.2f} J; dự phòng 30% => E_req = {E_req_J:.2f} J ({E_req_J/3.6:.2f} mWh)")
    log(f"Xung dòng đỉnh TX: I_peak = {I_tx_mA:.1f} mA trong {t_tx_s*1e3:.0f} ms (Q_tx = {I_tx_mA*t_tx_s:.2f} mC)")
    log("")

    return {
        "P_in_uW": P_in_uW,
        "P_load_avg_uW": P_load_avg_uW,
        "P_stor_draw_uW": P_stor_draw_uW,
        "E_harv_week_J": E_harv_week_J,
        "E_load_week_J": E_load_week_J,
        "E_weekend_J": E_weekend_J,
        "E_req_J": E_req_J,
        "I_tx_mA": I_tx_mA,
        "t_tx_s": t_tx_s,
    }


# ==============================================================================
# HÌNH 1: BIỂU ĐỒ RAGONE ĐỊNH LƯỢNG
# ==============================================================================
def make_fig1_ragone():
    fig, ax = plt.subplots(figsize=(7.6, 4.7))
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(0.3, 6200)
    ax.set_ylim(0.5, 5e4)
    ax.set_facecolor("#FFFFFF")

    # Đường hằng số thời gian xả tau = E / P (h -> s)
    E_line = np.logspace(-0.6, 3.9, 200)
    taus = [
        (1.0 / 3600.0, "1 s", 0.72, 2600),
        (1.0 / 60.0, "1 phút", 1.8, 108),
        (1.0, "1 giờ", 8.5, 8.5),
        (10.0, "10 giờ", 45.0, 4.5),
        (100.0, "100 giờ", 260.0, 2.6),
    ]
    for tau_h, label, lx, ly in taus:
        P_line = E_line / tau_h
        ax.plot(E_line, P_line, color="#CBD5E1", linestyle=":", linewidth=0.9, zorder=1)
        ax.text(lx, ly * 1.18, label, fontsize=8, color="#64748B", rotation=36,
                ha="center", va="center")

    # Hàm vẽ vùng công nghệ trong không gian log-log bằng đường cong ellipse log
    def draw_log_region(e_center, p_center, e_half_dec, p_half_dec, angle_deg,
                        facecolor, edgecolor, text, text_offset=(0, 0), fontsize=8.8):
        theta = np.linspace(0, 2 * np.pi, 160)
        x0 = e_half_dec * np.cos(theta)
        y0 = p_half_dec * np.sin(theta)
        rad = np.deg2rad(angle_deg)
        xr = x0 * np.cos(rad) - y0 * np.sin(rad)
        yr = x0 * np.sin(rad) + y0 * np.cos(rad)
        E_pts = 10 ** (np.log10(e_center) + xr)
        P_pts = 10 ** (np.log10(p_center) + yr)
        ax.fill(E_pts, P_pts, facecolor=facecolor, alpha=0.22, edgecolor=edgecolor,
                linewidth=1.8, zorder=3)
        tx = 10 ** (np.log10(e_center) + text_offset[0])
        ty = 10 ** (np.log10(p_center) + text_offset[1])
        ax.text(tx, ty, text, fontsize=fontsize, fontweight="bold", color=edgecolor,
                ha="center", va="center", zorder=5)

    # 1. Siêu tụ EDLC (1-10 Wh/kg, 1000-15000 W/kg)
    draw_log_region(3.2, 4200, 0.55, 0.58, -12, TEAL, TEAL,
                    "Siêu tụ\n(EDLC)", fontsize=9)

    # 2. Tụ lai Li-ion (LIC) (10-30 Wh/kg, 800-4000 W/kg)
    draw_log_region(16, 1500, 0.30, 0.38, -10, "#0284C7", "#0369A1",
                    "LIC\n(Tụ lai)", fontsize=8.2)

    # 3. Pin màng mỏng LiPON (50-180 Wh/kg theo vật liệu hoạt tính; tế bào đóng gói 10-80 Wh/kg; công suất 20-350 W/kg)
    draw_log_region(45, 110, 0.42, 0.45, -8, PURPLE, PURPLE,
                    "Pin màng mỏng\n(LiPON)", fontsize=8.5)

    # 4. Pin Li-ion (LTO: 60-90 Wh/kg, công suất cao; NMC/LFP: 100-260 Wh/kg, 150-1000 W/kg)
    draw_log_region(165, 360, 0.36, 0.48, -12, AMBER, "#B45309",
                    "Li-ion\n(NMC / LFP)", fontsize=9)
    draw_log_region(70, 900, 0.22, 0.32, 0, "#EA580C", "#C2410C",
                    "LTO", fontsize=8.2)

    # 5. Pin nhiên liệu vi mô (u-DMFC / u-PEMFC: 300-1500 Wh/kg, 5-120 W/kg)
    draw_log_region(750, 28, 0.45, 0.52, -8, CRIMSON, CRIMSON,
                    "Pin nhiên liệu\nvi mô (μ-DMFC/PEM)", fontsize=8.5)

    # 6. Dải bộ thu hoạch năng lượng (Năng lượng môi trường -> vô hạn, công suất riêng thấp 1-30 W/kg)
    box = FancyBboxPatch((2200, 1.0), 3300, 38,
                         boxstyle="round,pad=0.02",
                         facecolor="#DCFCE7", edgecolor=GREEN,
                         linestyle="--", linewidth=1.8, alpha=0.55, zorder=2)
    ax.add_patch(box)
    ax.text(3650, 8.2, "Bộ thu hoạch\nnăng lượng\n($E \\to \\infty$)", fontsize=8.3,
            fontweight="bold", color=GREEN, ha="center", va="center", zorder=5)

    # Mũi tên giải thích hệ lưu trữ lai (HESS)
    ax.annotate("Kết hợp Lai (HESS):\nCông suất siêu tụ + Năng lượng pin",
                xy=(5.5, 2200), xytext=(55, 8500),
                arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.4, connectionstyle="arc3,rad=0.18"),
                fontsize=8.2, fontweight="bold", color=NAVY,
                bbox=dict(boxstyle="round,pad=0.3", fc="#EFF6FF", ec=NAVY, lw=0.8),
                zorder=6)

    ax.set_xlabel("Năng lượng riêng (Wh/kg) — thang log", fontsize=10, fontweight="bold", color=NAVY)
    ax.set_ylabel("Công suất riêng (W/kg) — thang log", fontsize=10, fontweight="bold", color=NAVY)
    ax.set_title("Biểu đồ Ragone định lượng các công nghệ lưu trữ cho hệ thu hoạch năng lượng",
                 fontsize=10.5, fontweight="bold", color=NAVY, pad=10)
    ax.grid(True, which="major", alpha=0.45)

    out_path = os.path.join(FIG_DIR, "fig1_ragone.pdf")
    fig.savefig(out_path)
    plt.close(fig)
    log(f"Đã xuất {out_path}")


# ==============================================================================
# HÌNH 2: MÔ HÌNH TỰ XẢ & DÒNG RÒ (ZUBIETA-BONERT + RICKETTS-TON-THAT)
# ==============================================================================
def simulate_zubieta_bonert_self_discharge(t_hours, V0=2.7, Rp=1200000.0):
    """
    Mô phỏng mạch tương đương 3 nhánh Zubieta-Bonert cho siêu tụ EDLC 1.0 F / 2.7 V
    sau khi sạc nhanh (10 phút ở 2.7 V) rồi để hở mạch 72 giờ.
    Tham số đặc trưng từ Zubieta & Bonert (2000) quy đổi cho tụ 1.0 F:
      - Nhánh tức thời: C1 = 0.72 F, R1 = 0.20 Ohm (tau1 ~ 0.14 s)
      - Nhánh trễ:      C2 = 0.16 F, R2 = 2.0 kOhm (tau2 ~ 320 s ~ 5.3 min)
      - Nhánh dài hạn:  C3 = 0.12 F, R3 = 100 kOhm (tau3 ~ 12000 s ~ 3.3 h)
      - Nhánh rò song song: Rp = 1.2 MOhm (điển hình ~2.25 uA @ 2.7 V)
        hoặc Rp = 270 kOhm (giới hạn max datasheet Eaton HV0810: 10 uA @ 72h)
    """
    C1, R1 = 0.72, 0.20
    C2, R2 = 0.16, 2000.0
    C3, R3 = 0.12, 100000.0

    # Trạng thái sau sạc nhanh 10 phút: C1 nạp 100%, C2 nạp ~85%, C3 chỉ nạp ~5%
    v1 = V0
    v2 = V0 * (1.0 - np.exp(-600.0 / (R2 * C2)))
    v3 = V0 * (1.0 - np.exp(-600.0 / (R3 * C3)))

    t_sec = t_hours * 3600.0
    dt = 2.0
    n_steps = int(t_sec[-1] / dt) + 1
    v_hist = np.zeros(n_steps)
    i_eff_hist = np.zeros(n_steps)

    G1, G2, G3, Gp = 1.0 / R1, 1.0 / R2, 1.0 / R3, 1.0 / Rp
    G_tot = G1 + G2 + G3 + Gp

    for k in range(n_steps):
        vt = (G1 * v1 + G2 * v2 + G3 * v3) / G_tot
        v_hist[k] = vt
        t_cur = k * dt
        i_hold = (V0 / Rp) + (V0 / R2) * np.exp(-t_cur / (R2 * C2)) * 0.15 + (V0 / R3) * np.exp(-t_cur / (R3 * C3)) * 0.95
        i_eff_hist[k] = i_hold

        i2 = (vt - v2) * G2
        i3 = (vt - v3) * G3
        ip = vt * Gp
        i1 = -(i2 + i3 + ip)
        v1 += (i1 / C1) * dt
        v2 += (i2 / C2) * dt
        v3 += (i3 / C3) * dt

    idx = np.clip((t_sec / dt).astype(int), 0, n_steps - 1)
    return v_hist[idx], i_eff_hist[idx]


def make_fig2_self_discharge():
    t_h = np.linspace(0, 72, 721)

    # (a) Sụt áp mạch hở V(t)/V0 trong 72h (điển hình Rp = 1.2 MOhm)
    v_edlc_zb, _ = simulate_zubieta_bonert_self_discharge(t_h, V0=2.7, Rp=1200000.0)
    v_edlc_norm = v_edlc_zb / 2.7

    # So sánh các cơ chế Ricketts & Ton-That (2000) chuẩn hóa trên cùng 72h
    v_diff_norm = np.clip(1.0 - 0.028 * np.sqrt(t_h), 0.5, 1.0)
    v_act_norm = np.clip(1.0 - 0.048 * np.log(1.0 + t_h / 1.5), 0.5, 1.0)
    v_liion_norm = np.exp(-t_h / (720.0 / 0.04))
    v_lipon_norm = np.exp(-t_h / (8760.0 / 0.03))

    # (b) Dòng rò theo thời gian (uA) - thang log (dùng spec max 10 uA @ 72h cho Eaton HV0810)
    t_h_pos = np.linspace(0.25, 72, 400)
    _, i_hv_max_A = simulate_zubieta_bonert_self_discharge(t_h_pos, V0=2.7, Rp=270000.0)
    _, i_hv_typ_A = simulate_zubieta_bonert_self_discharge(t_h_pos, V0=2.7, Rp=1200000.0)
    i_hv_uA = i_hv_max_A * 1e6                              # Eaton HV 1 F max spec (~30 uA -> 10 uA @ 72h)
    i_hv_typ_uA = i_hv_typ_A * 1e6                          # EDLC 1 F điển hình (~22 uA -> 2.3 uA @ 72h)
    i_capxx_uA = 0.8 + 10.0 * np.exp(-t_h_pos / 5.0)        # CAP-XX GW209 0.1 F (< 1 uA @ 72-120h)
    i_lir2032_uA = np.full_like(t_h_pos, 2.5)               # LIR2032 45 mAh @ 4%/tháng ~ 2.5 uA
    i_lipon_uA = np.full_like(t_h_pos, 0.0024)              # EFL700A39 0.7 mAh @ 3%/năm ~ 2.4 nA

    log("=" * 72)
    log("2. KẾT QUẢ MÔ PHỎNG TỰ XẢ (72 GIỜ)")
    log("=" * 72)
    log(f"Siêu tụ EDLC 1F điển hình (Zubieta-Bonert, Rp=1.2MΩ): V(72h)/V0 = {v_edlc_norm[-1]*100:.1f}% (năng lượng còn {(v_edlc_norm[-1]**2)*100:.1f}%)")
    log(f"  - Dòng rò đo (max spec Eaton HV): t=1h: {i_hv_uA[np.argmin(np.abs(t_h_pos-1))]:.1f} uA -> t=72h: {i_hv_uA[-1]:.1f} uA")
    log(f"  - Dòng rò đo (điển hình 1F):      t=1h: {i_hv_typ_uA[np.argmin(np.abs(t_h_pos-1))]:.1f} uA -> t=72h: {i_hv_typ_uA[-1]:.1f} uA")
    log(f"Siêu tụ rò thấp 0.1F (CAP-XX): I_leak(72h) = {i_capxx_uA[-1]:.2f} uA")
    log(f"Pin Li-ion LIR2032 (4%/tháng): I_leak ~ {i_lir2032_uA[0]:.2f} uA")
    log(f"Pin màng mỏng LiPON EFL700A39 (3%/năm): I_leak ~ {i_lipon_uA[0]*1e3:.2f} nA ({i_lipon_uA[0]:.4f} uA)")
    log("")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))

    # Subplot 1: Điện áp mạch hở chuẩn hóa
    ax1.plot(t_h, v_lipon_norm * 100, color=PURPLE, lw=2.2, label="Pin màng mỏng LiPON (~3%/năm)")
    ax1.plot(t_h, v_liion_norm * 100, color=AMBER, lw=2.0, linestyle="--", label="Li-ion LIR2032 (~4%/tháng)")
    ax1.plot(t_h, v_edlc_norm * 100, color=TEAL, lw=2.5, label="EDLC 1 F (Mô hình 3 nhánh Z–B)")
    ax1.plot(t_h, v_diff_norm * 100, color=CRIMSON, lw=1.4, linestyle=":", label=r"Khuếch tán ($\propto \sqrt{t}$, Ricketts)")
    ax1.plot(t_h, v_act_norm * 100, color=SLATE, lw=1.4, linestyle="-.", label=r"Hoạt hóa Faradaic ($\propto \ln t$)")

    ax1.annotate("Sụt áp nhanh (0–6h)\ndo tái phân bố điện tích\n(nhánh $R_2C_2, R_3C_3$)",
                 xy=(4.5, v_edlc_norm[45]*100), xytext=(22, 87),
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.2),
                 fontsize=7.6, color=NAVY,
                 bbox=dict(boxstyle="round,pad=0.25", fc="#F0FDFA", ec=TEAL, lw=0.7))

    ax1.set_xlim(0, 72)
    ax1.set_ylim(68, 102)
    ax1.set_xlabel("Thời gian hở mạch (giờ)", fontsize=9.5, fontweight="bold", color=NAVY)
    ax1.set_ylabel("Điện áp chuẩn hóa $V(t)/V_0$ (%)", fontsize=9.5, fontweight="bold", color=NAVY)
    ax1.set_title("(a) Sụt áp mạch hở & tái phân bố điện tích", fontsize=10, fontweight="bold", color=NAVY)
    ax1.grid(True, alpha=0.45)
    ax1.legend(loc="lower left", fontsize=7.5, frameon=True, facecolor="white", framealpha=0.92)

    # Subplot 2: Dòng rò theo thời gian (log)
    ax2.set_yscale("log")
    ax2.plot(t_h_pos, i_hv_uA, color=TEAL, lw=2.3, label="EDLC 1 F (Eaton HV, giới hạn max)")
    ax2.plot(t_h_pos, i_hv_typ_uA, color="#0D9488", lw=1.7, linestyle=":", label="EDLC 1 F (điển hình)")
    ax2.plot(t_h_pos, i_capxx_uA, color="#0284C7", lw=2.0, linestyle="--", label="EDLC rò thấp 0,1 F (CAP-XX)")
    ax2.plot(t_h_pos, i_lir2032_uA, color=AMBER, lw=2.0, linestyle="-.", label="Li-ion LIR2032 (4%/tháng)")
    ax2.plot(t_h_pos, i_lipon_uA, color=PURPLE, lw=2.3, label="Pin màng mỏng LiPON (~2,4 nA)")

    ax2.axhline(8.8, color=CRIMSON, lw=1.5, linestyle=":", zorder=2)
    ax2.text(36, 5.2, "Dòng tải TB nút IAQ (8,8 μA)", fontsize=7.8, fontweight="bold", color=CRIMSON)
    ax2.axhspan(8.8, 220, color=CRIMSON, alpha=0.07, zorder=1)
    ax2.text(44, 58, "Vùng tự xả > tải\n(Nguy cơ phá vỡ ENO)", fontsize=7.8,
             color=CRIMSON, ha="center", style="italic")

    ax2.set_xlim(0, 72)
    ax2.set_ylim(1e-3, 220)
    ax2.set_xlabel("Thời gian giữ áp (giờ)", fontsize=9.5, fontweight="bold", color=NAVY)
    ax2.set_ylabel("Dòng rò tương đương $I_{\\mathrm{leak}}$ (μA) — thang log", fontsize=9.5, fontweight="bold", color=NAVY)
    ax2.set_title("(b) So sánh dòng rò với tải nút IoT", fontsize=10, fontweight="bold", color=NAVY)
    ax2.grid(True, which="major", alpha=0.45)
    ax2.legend(loc="lower right", fontsize=7.2, frameon=True, facecolor="white", framealpha=0.92)

    plt.tight_layout(w_pad=2.0)
    out_path = os.path.join(FIG_DIR, "fig2_self_discharge.pdf")
    fig.savefig(out_path)
    plt.close(fig)
    log(f"Đã xuất {out_path}")


# ==============================================================================
# HÌNH 3: TUỔI THỌ CHU KỲ (DoD) & LÃO HÓA LỊCH (ARRHENIUS - EYRING)
# ==============================================================================
def make_fig3_aging_lifecycle():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))

    # Subplot (a): Cycle life vs DoD (Wöhler power law: N = k * DoD^(-z))
    dod = np.linspace(0.05, 1.0, 200)
    N_nmc   = 600.0   * (dod ** -1.35)   # LIR2032 / NMC: ~600 @ 100%, ~13k @ 10%
    N_lfp   = 2500.0  * (dod ** -1.15)   # LFP: ~2500 @ 100%, ~35k @ 10%
    N_lipon = 1200.0  * (dod ** -0.68)   # Thin-film LiPON (CBC050: ~1k@50% -> ~5.7k@10%; EFL700: 4k@75%)
    N_lto   = 15000.0 * (dod ** -0.45)   # Nichicon SLB LTO: ~15k @ 100%, >40k @ 10%
    N_edlc  = np.full_like(dod, 5e5)     # EDLC: >= 500,000 chu kỳ

    ax1.set_yscale("log")
    ax1.plot(dod * 100, N_edlc, color=TEAL, lw=2.4, label=r"Siêu tụ EDLC ($\geq 5\times 10^5$ chu kỳ)")
    ax1.plot(dod * 100, N_lto, color="#EA580C", lw=2.3, label="Pin LTO (Nichicon SLB)")
    ax1.plot(dod * 100, N_lipon, color=PURPLE, lw=2.2, linestyle="--", label="Pin màng mỏng LiPON")
    ax1.plot(dod * 100, N_lfp, color=GREEN, lw=2.0, linestyle="-.", label="Li-ion LFP")
    ax1.plot(dod * 100, N_nmc, color=CRIMSON, lw=2.2, label="Li-ion NMC / LIR2032")

    # Đường yêu cầu 10 năm x 365 ngày = 3,650 chu kỳ ngày
    ax1.axhline(3650, color=NAVY, lw=1.3, linestyle=":", zorder=2)
    ax1.text(72, 4700, "Mốc 10 năm\n(3.650 chu kỳ/ngày)", fontsize=7.6,
             fontweight="bold", color=NAVY, ha="center")

    ax1.set_xlim(5, 100)
    ax1.set_ylim(300, 1.5e6)
    ax1.set_xlabel("Độ sâu xả DoD (%)", fontsize=9.5, fontweight="bold", color=NAVY)
    ax1.set_ylabel("Số chu kỳ đến 80% dung lượng ($N_{\\mathrm{cyc}}$)", fontsize=9.5, fontweight="bold", color=NAVY)
    ax1.set_title("(a) Đường cong tuổi thọ chu kỳ theo DoD", fontsize=10, fontweight="bold", color=NAVY)
    ax1.grid(True, which="major", alpha=0.45)
    ax1.legend(loc="lower left", fontsize=7.4, frameon=True, facecolor="white", framealpha=0.92)

    # Subplot (b): Tuổi thọ lịch theo nhiệt độ T (Arrhenius-Eyring cho EDLC vs Li-ion NMC)
    # Quy tắc chuẩn Maxwell / Eaton: L(T, V) = L_ref * 2^((T_ref - T)/10) * 2^((V_ref - V)/0.1)
    # Với L_ref = 1000 h @ 65°C, 2.7 V => @ 25°C, 2.7V là 1000 * 2^4 = 16,000 h (~1.8 năm)
    # Nếu hạ áp xuống 2.5 V @ 25°C => 1.8 * 2^2 = 7.3 năm; 2.3 V @ 25°C => 29 năm!
    T_c = np.linspace(20, 65, 200)
    def edlc_life_years(T, V, L_ref_h=1500.0, T_ref=65.0, V_ref=2.7):
        L_h = L_ref_h * (2.0 ** ((T_ref - T) / 10.0)) * (2.0 ** ((V_ref - V) / 0.1))
        return L_h / 8760.0

    # Li-ion NMC calendar life (Arrhenius + SEI sqrt(t)):
    # Q_loss_cal = k_cal * exp(-Ea/(R*T)) * t^0.5 = 20% => t_EoL ~ exp(2*Ea/(R*T))
    # Hiệu chỉnh thực tế: @ 25°C & SoC=90% ~ 6 năm; @ 45°C ~ 2.2 năm (tốc độ suy giảm tăng ~2x mỗi 10-12°C)
    T_K = T_c + 273.15
    Ea_J = 32000.0  # 32 kJ/mol
    R_gas = 8.314
    L_nmc_90 = 5.5 * np.exp((Ea_J / R_gas) * (1.0 / T_K - 1.0 / 298.15))
    L_nmc_50 = 10.5 * np.exp((Ea_J / R_gas) * (1.0 / T_K - 1.0 / 298.15))

    ax2.set_yscale("log")
    ax2.plot(T_c, edlc_life_years(T_c, 2.3), color=TEAL, lw=2.3, label="EDLC hạ áp V = 2,3 V (de-rating)")
    ax2.plot(T_c, edlc_life_years(T_c, 2.5), color="#0284C7", lw=2.0, linestyle="--", label="EDLC V = 2,5 V")
    ax2.plot(T_c, edlc_life_years(T_c, 2.7), color=SLATE, lw=1.8, linestyle=":", label="EDLC định mức V = 2,7 V")
    ax2.plot(T_c, L_nmc_90, color=CRIMSON, lw=2.2, label="Li-ion NMC (SoC 90% — SEI)")
    ax2.plot(T_c, L_nmc_50, color=AMBER, lw=1.9, linestyle="-.", label="Li-ion NMC (SoC 50%)")

    ax2.axhline(10.0, color=NAVY, lw=1.3, linestyle=":")
    ax2.text(30, 12.2, "Mục tiêu 10 năm", fontsize=8, fontweight="bold", color=NAVY, ha="center")
    ax2.axvspan(25, 35, color="#FEF3C7", alpha=0.45, zorder=1)
    ax2.text(30, 0.28, "Nhiệt độ\ntòa nhà VN\n(25–35°C)", fontsize=7.5, color="#92400E", ha="center")

    ax2.set_xlim(20, 65)
    ax2.set_ylim(0.2, 60)
    ax2.set_xlabel("Nhiệt độ vận hành $T$ (°C)", fontsize=9.5, fontweight="bold", color=NAVY)
    ax2.set_ylabel("Tuổi thọ lịch dự kiến (năm) — thang log", fontsize=9.5, fontweight="bold", color=NAVY)
    ax2.set_title("(b) Lão hóa lịch theo Nhiệt độ & Điện áp (Arrhenius–Eyring)", fontsize=10, fontweight="bold", color=NAVY)
    ax2.grid(True, which="major", alpha=0.45)
    ax2.legend(loc="upper right", fontsize=7.2, frameon=True, facecolor="white", framealpha=0.92)

    plt.tight_layout(w_pad=2.0)
    out_path = os.path.join(FIG_DIR, "fig3_aging_lifecycle.pdf")
    fig.savefig(out_path)
    plt.close(fig)
    log(f"Đã xuất {out_path}")

    log("=" * 72)
    log("3. KIỂM TRA TUỔI THỌ LỊCH TẠI 30°C")
    log("=" * 72)
    T30 = 30.0
    log(f"EDLC @ 30°C, 2.7 V: {edlc_life_years(T30, 2.7):.1f} năm | @ 2.5 V: {edlc_life_years(T30, 2.5):.1f} năm | @ 2.3 V: {edlc_life_years(T30, 2.3):.1f} năm")
    L_nmc30 = 5.5 * np.exp((Ea_J / R_gas) * (1.0 / (T30 + 273.15) - 1.0 / 298.15))
    log(f"Li-ion NMC @ 30°C, SoC 90%: {L_nmc30:.1f} năm")
    log("")


# ==============================================================================
# HÌNH 4: MÔ PHỎNG VẬN HÀNH 7 NGÀY (168 GIỜ) - KIỂM CHỨNG ENO QUA CUỐI TUẦN
# ==============================================================================
def make_fig4_weekly_eno(budget):
    # Bước thời gian 6 phút = 0.1 giờ trong 168 giờ (Bắt đầu 08:00 Thứ 2 -> 08:00 Thứ 2 tuần sau)
    dt_h = 0.1
    dt_s = dt_h * 3600.0
    t_h = np.arange(0, 168.0 + dt_h / 2, dt_h)
    n = len(t_h)

    # Hồ sơ công suất thu hoạch P_in(t) [uW]:
    # Thứ 2 - Thứ 6 (ngày 0..4): có đèn văn phòng 10h/ngày (từ 0..10h mỗi ngày, dạng hình thang mượt)
    # Thứ 7 - Chủ nhật (t = 106h đến 168h => 62 giờ tối liên tục!)
    P_in_uW = np.zeros(n)
    for i, t in enumerate(t_h):
        day = int(t // 24.0)
        hod = t % 24.0
        if day < 5 and hod < 10.0:
            # Sáng đầy đủ 500 lux trong 10h làm việc
            P_in_uW[i] = budget["P_in_uW"]  # 272 uW

    P_load_uW = budget["P_stor_draw_uW"]  # 29.97 uW rút từ lưu trữ

    # --- Phương án 1: Siêu tụ đơn lẻ 1.0 F / 5.0 V (2x Eaton HV0810 2F nối tiếp -> 1F/5.4V, Vmax=4.8V, Vmin=2.0V)
    # I_leak(V) = I_leak_nom * (V / V_nom), với I_leak_nom = 10 uA @ 4.8 V
    C_sc1 = 1.0
    V_sc1 = np.zeros(n)
    V_sc1[0] = 4.6
    V_sc_max, V_sc_min = 4.8, 2.0
    for i in range(n - 1):
        v = V_sc1[i]
        P_leak = (10.0 * (v / 4.8)) * v  # uW
        P_net = (P_in_uW[i] - P_load_uW - P_leak) * 1e-6  # W
        E_cur = 0.5 * C_sc1 * v * v
        E_nxt = np.clip(E_cur + P_net * dt_s, 0.5 * C_sc1 * 0.5**2, 0.5 * C_sc1 * V_sc_max**2)
        V_sc1[i + 1] = math.sqrt(2.0 * E_nxt / C_sc1)

    # --- Phương án 2: Siêu tụ đơn lẻ 1.8 F rò thấp (Vmax=4.8V, I_leak_nom=3.0 uA @ 4.8V)
    C_sc2 = 1.8
    V_sc2 = np.zeros(n)
    V_sc2[0] = 4.6
    for i in range(n - 1):
        v = V_sc2[i]
        P_leak = (3.0 * (v / 4.8)) * v
        P_net = (P_in_uW[i] - P_load_uW - P_leak) * 1e-6
        E_cur = 0.5 * C_sc2 * v * v
        E_nxt = np.clip(E_cur + P_net * dt_s, 0.5 * C_sc2 * 0.5**2, 0.5 * C_sc2 * V_sc_max**2)
        V_sc2[i + 1] = math.sqrt(2.0 * E_nxt / C_sc2)

    # --- Phương án 3: Hệ Lai (Hybrid) = 2x Pin màng mỏng EFL700A39 (1.4 mAh @ 3.9V = 19.66 J) + Tụ đệm xung CAP-XX 100 mF (I_leak = 0.8 uA)
    E_tf_max = 2.0 * 0.7e-3 * 3600.0 * 3.9  # 19.656 J
    soc_tf = np.zeros(n)
    soc_tf[0] = 0.90
    for i in range(n - 1):
        P_leak_hyb = 0.8 * 3.9 + 0.0048 * 3.9  # ~3.14 uW (chủ yếu do tụ đệm CAP-XX 0.8 uA)
        P_net = (P_in_uW[i] - P_load_uW - P_leak_hyb) * 1e-6
        eff = 0.95 if P_net > 0 else 1.0 / 0.97
        soc_nxt = soc_tf[i] + (P_net * eff * dt_s) / E_tf_max
        soc_tf[i + 1] = np.clip(soc_nxt, 0.0, 1.0)

    # --- Phương án 4: Pin LTO vi mô Nichicon SLB08115L140 (14 mAh @ 2.4V = 120.96 J, rò ~0.3 uA)
    E_lto_max = 14.0e-3 * 3600.0 * 2.4  # 120.96 J
    soc_lto = np.zeros(n)
    soc_lto[0] = 0.94
    for i in range(n - 1):
        P_leak_lto = 0.3 * 2.4  # 0.72 uW
        P_net = (P_in_uW[i] - P_load_uW - P_leak_lto) * 1e-6
        eff = 0.95 if P_net > 0 else 1.0 / 0.97
        soc_nxt = soc_lto[i] + (P_net * eff * dt_s) / E_lto_max
        soc_lto[i + 1] = np.clip(soc_nxt, 0.0, 1.0)

    soc_sc1 = np.clip((V_sc1**2 - V_sc_min**2) / (V_sc_max**2 - V_sc_min**2), -0.05, 1.0)
    soc_sc2 = np.clip((V_sc2**2 - V_sc_min**2) / (V_sc_max**2 - V_sc_min**2), -0.05, 1.0)

    wknd_mask = t_h >= 106.0
    bo_idx = np.where(V_sc1 < V_sc_min)[0]
    bo_time = t_h[bo_idx[0]] if len(bo_idx) > 0 else None

    wk_sc2_min = soc_sc2[wknd_mask].min() * 100.0
    wk_tf_min  = soc_tf[wknd_mask].min() * 100.0
    wk_tf_dod  = (soc_tf[wknd_mask][0] - soc_tf[wknd_mask].min()) * 100.0
    wk_lto_min = soc_lto[wknd_mask].min() * 100.0
    wk_lto_dod = (soc_lto[wknd_mask][0] - soc_lto[wknd_mask].min()) * 100.0

    log("=" * 72)
    log("4. KẾT QUẢ MÔ PHỎNG VẬN HÀNH 7 NGÀY (62 GIỜ TỐI CUỐI TUẦN)")
    log("=" * 72)
    log(f"Siêu tụ EDLC 1 F (I_leak=10uA): V_min = {V_sc1.min():.2f} V -> {'BROWN-OUT tại t=' + f'{bo_time:.1f} h' if bo_time else 'OK'}")
    log(f"Siêu tụ EDLC 1.8 F (I_leak=3.0uA): V_min = {V_sc2[wknd_mask].min():.2f} V (SoC min cuối tuần = {wk_sc2_min:.1f}%)")
    log(f"Hệ Lai (2x EFL700A39 1.4mAh + CAP-XX 100mF): SoC min cuối tuần = {wk_tf_min:.1f}% (DoD cuối tuần = {wk_tf_dod:.1f}%)")
    log(f"Pin LTO vi mô (SLB08115L140 14mAh): SoC min cuối tuần = {wk_lto_min:.1f}% (DoD cuối tuần = {wk_lto_dod:.1f}%)")
    log("")

    fig, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(9.8, 5.0), sharex=True,
                                         gridspec_kw={"height_ratios": [1.0, 2.2]})

    for ax in (ax_top, ax_bot):
        ax.axvspan(106, 168, color="#FEE2E2", alpha=0.45, zorder=0)

    ax_top.fill_between(t_h, 0, P_in_uW, color="#FDE68A", alpha=0.75, step="post",
                        label="Công suất thu hữu ích $P_{\\mathrm{in}}$ (272 μW, 10h/ngày)")
    ax_top.plot(t_h, np.full_like(t_h, P_load_uW), color=NAVY, lw=1.8, linestyle="--",
                label="Công suất rút TB $P_{\\mathrm{stor}}$ (30,0 μW)")
    ax_top.text(137, 175, "Cuối tuần: 62 giờ tối liên tục\n($P_{\\mathrm{in}} = 0$)",
                fontsize=8.2, fontweight="bold", color=CRIMSON, ha="center")
    ax_top.set_ylabel("Công suất (μW)", fontsize=9, fontweight="bold", color=NAVY)
    ax_top.set_ylim(0, 325)
    ax_top.set_title("Mô phỏng vận hành ENO 7 ngày (Nút cảm biến IAQ LoRaWAN, PV 20 cm² @ 500 lux)",
                     fontsize=10.2, fontweight="bold", color=NAVY)
    ax_top.grid(True, alpha=0.4)
    ax_top.legend(loc="upper left", fontsize=7.6, frameon=True, facecolor="white", framealpha=0.9)

    def vn(val, dec=1):
        return f"{val:.{dec}f}".replace(".", ",")

    ax_bot.plot(t_h, soc_lto * 100, color="#EA580C", lw=2.3,
                label=f"Pin LTO vi mô (SLB08115L140, 14 mAh) — DoD cuối tuần {vn(wk_lto_dod)}%")
    ax_bot.plot(t_h, soc_tf * 100, color=PURPLE, lw=2.4,
                label=f"Hệ Lai: 2×EFL700A39 (1,4 mAh) + CAP-XX 100 mF — DoD {vn(wk_tf_dod)}%")
    ax_bot.plot(t_h, soc_sc2 * 100, color=TEAL, lw=2.0, linestyle="--",
                label=f"Siêu tụ đơn 1,8 F rò thấp (3 μA) — SoC min {vn(wk_sc2_min)}%")
    ax_bot.plot(t_h, soc_sc1 * 100, color=CRIMSON, lw=2.2, linestyle="-.",
                label="Siêu tụ đơn 1,0 F (Eaton HV, 10 μA) — SẬP NGUỒN (Brown-out)")

    ax_bot.axhline(0, color=CRIMSON, lw=1.3, linestyle=":")
    ax_bot.text(92, 4.0, "Ngưỡng cạn / Brown-out ($V_{\\min} = 2{,}0$ V)", fontsize=7.8,
                fontweight="bold", color=CRIMSON, ha="center")

    if bo_time is not None:
        ax_bot.scatter([bo_time], [0], color=CRIMSON, s=55, zorder=6)
        ax_bot.annotate(f"Brown-out tại t = {vn(bo_time)} h\n(Chiều Chủ nhật)",
                        xy=(bo_time, 0), xytext=(bo_time - 32, 22),
                        arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=1.3),
                        fontsize=8, fontweight="bold", color=CRIMSON,
                        bbox=dict(boxstyle="round,pad=0.25", fc="#FEF2F2", ec=CRIMSON, lw=0.8))

    ax_bot.set_xlim(0, 168)
    ax_bot.set_ylim(-8, 108)
    ax_bot.set_xticks([0, 24, 48, 72, 96, 120, 144, 168])
    ax_bot.set_xticklabels(["T2\n08:00", "T3\n08:00", "T4\n08:00", "T5\n08:00",
                            "T6\n08:00", "T7\n08:00", "CN\n08:00", "T2\n08:00"], fontsize=8.5)
    ax_bot.set_xlabel("Thời gian vận hành trong tuần (giờ)", fontsize=9.5, fontweight="bold", color=NAVY)
    ax_bot.set_ylabel("Năng lượng khả dụng SoC (%)", fontsize=9.5, fontweight="bold", color=NAVY)
    ax_bot.grid(True, alpha=0.45)
    ax_bot.legend(loc="lower left", fontsize=7.5, frameon=True, facecolor="white", framealpha=0.93)

    plt.tight_layout(h_pad=0.7)
    out_path = os.path.join(FIG_DIR, "fig4_weekly_eno_sim.pdf")
    fig.savefig(out_path)
    plt.close(fig)
    log(f"Đã xuất {out_path}")


# ==============================================================================
# HÌNH 5: MÔ PHỎNG QUÁ ĐỘ XUNG PHÁT LORA TX (28 mA / 60 ms) - HIỆU ỨNG ESR
# ==============================================================================
def make_fig5_tx_burst_transient():
    # Thời gian: 0 -> 140 ms, bước 0.1 ms
    # Xung TX: t in [20 ms, 80 ms], I_load = 28 mA; ngoài xung I_load = 0.0025 mA
    dt = 1e-4  # 0.1 ms
    t_s = np.arange(0, 0.140 + dt / 2, dt)
    t_ms = t_s * 1e3
    n = len(t_s)
    I_load = np.where((t_ms >= 20.0) & (t_ms <= 80.0), 0.028, 2.5e-6)

    # 1. Pin màng mỏng EFL700A39 đơn lẻ: Voc = 3.9 V, R_int = 100 Ohm
    V_tf_only = 3.9 - I_load * 100.0

    # 2. Siêu tụ coin Eaton KR-5R5 1.0 F đơn lẻ (giả sử đang ở 3.3 V): ESR = 30 Ohm
    V_kr = np.zeros(n)
    v_c = 3.3
    for i in range(n):
        V_kr[i] = v_c - I_load[i] * 30.0
        v_c -= (I_load[i] / 1.0) * dt

    # 3. Kiến trúc Lai: Pin màng mỏng EFL700A39 (Voc=3.9 V, R_bat=100 Ohm) // Tụ đệm CAP-XX 100 mF (ESR=0.10 Ohm)
    R_bat = 100.0
    C_buf = 0.100  # 100 mF
    R_cap = 0.10   # 100 mOhm
    Voc_bat = 3.9
    v_cb = Voc_bat
    V_hyb = np.zeros(n)
    I_bat_hyb = np.zeros(n)
    I_cap_hyb = np.zeros(n)

    # Phương trình nút: (V_out - Voc_bat)/R_bat + (V_out - v_cb)/R_cap + I_load = 0
    G_bat = 1.0 / R_bat
    G_cap = 1.0 / R_cap
    G_sum = G_bat + G_cap
    for i in range(n):
        v_out = (G_bat * Voc_bat + G_cap * v_cb - I_load[i]) / G_sum
        i_bat = (Voc_bat - v_out) * G_bat
        i_cap = (v_cb - v_out) * G_cap
        V_hyb[i] = v_out
        I_bat_hyb[i] = i_bat
        I_cap_hyb[i] = i_cap
        v_cb -= (i_cap / C_buf) * dt

    # 4. Pin LTO vi mô Nichicon SLB08115L140: Voc = 2.4 V, ESR = 0.5 Ohm
    V_lto = 2.4 - I_load * 0.5

    dv_tf = 3.9 - V_tf_only.min()
    dv_kr = 3.3 - V_kr.min()
    dv_hyb = 3.9 - V_hyb.min()
    dv_lto = 2.4 - V_lto.min()

    log("=" * 72)
    log("5. KẾT QUẢ MÔ PHỎNG QUÁ ĐỘ XUNG PHÁT LORA TX (28 mA, 60 ms)")
    log("=" * 72)
    log(f"Pin màng mỏng đơn lẻ (R=100 Ω): V_min = {V_tf_only.min():.2f} V (ΔV = {dv_tf*1e3:.0f} mV) -> BROWN-OUT!")
    log(f"Siêu tụ coin Eaton KR (ESR=30 Ω): V_min = {V_kr.min():.2f} V (ΔV = {dv_kr*1e3:.0f} mV) -> Nguy hiểm!")
    log(f"Kiến trúc Lai (EFL700A39 + CAP-XX 100 mF, 0.1 Ω): V_min = {V_hyb.min():.3f} V (ΔV = {dv_hyb*1e3:.1f} mV)")
    log(f"  - Dòng đỉnh rút từ tụ đệm: {I_cap_hyb.max()*1e3:.2f} mA ({I_cap_hyb.max()/0.028*100:.1f}%)")
    log(f"  - Dòng đỉnh rút từ pin màng mỏng: {I_bat_hyb.max()*1e3:.2f} mA (giảm >140 lần, nằm sâu dưới ngưỡng 10 mA!)")
    log(f"Pin LTO Nichicon SLB08115L140 (ESR=0.5 Ω): V_min = {V_lto.min():.3f} V (ΔV = {dv_lto*1e3:.1f} mV)")
    log("")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))

    # Subplot (a): Sụt áp quá độ
    ax1.axvspan(20, 80, color="#FEF3C7", alpha=0.55, zorder=0, label="Xung phát LoRa TX (28 mA, 60 ms)")
    ax1.plot(t_ms, V_hyb, color=PURPLE, lw=2.5, label="Hệ Lai: EFL700A39 + CAP-XX 100 mF (ΔV = 19,5 mV)")
    ax1.plot(t_ms, V_kr, color=TEAL, lw=2.0, linestyle="--", label="EDLC coin Eaton KR 1 F, 30 Ω (ΔV = 842 mV)")
    ax1.plot(t_ms, V_lto, color="#EA580C", lw=2.1, linestyle="-.", label="Pin LTO SLB08115, 0,5 Ω (ΔV = 14 mV)")
    ax1.plot(t_ms, V_tf_only, color=CRIMSON, lw=2.2, label="Pin màng mỏng EFL700A39 đơn lẻ, 100 Ω (ΔV = 2,8 V!)")

    ax1.axhline(2.0, color=CRIMSON, lw=1.3, linestyle=":")
    ax1.text(110, 2.08, "Ngưỡng cắt xả xung (2,0 V)", fontsize=7.6, fontweight="bold",
             color=CRIMSON, ha="center")
    ax1.annotate("Sập nguồn ngay lập tức!\n($V_{\\mathrm{out}} = 1{,}10$ V < 2,0 V)",
                 xy=(50, 1.12), xytext=(50, 1.54),
                 arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=1.3),
                 fontsize=7.8, fontweight="bold", color=CRIMSON, ha="center",
                 bbox=dict(boxstyle="round,pad=0.22", fc="#FEF2F2", ec=CRIMSON, lw=0.7))

    ax1.set_xlim(0, 140)
    ax1.set_ylim(0.85, 5.45)
    ax1.set_yticks([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0])
    ax1.set_xlabel("Thời gian (ms)", fontsize=9.5, fontweight="bold", color=NAVY)
    ax1.set_ylabel("Điện áp đầu cực $V_{\\mathrm{out}}$ (V)", fontsize=9.5, fontweight="bold", color=NAVY)
    ax1.set_title("(a) Sụt áp tức thời khi phát xung LoRa 28 mA", fontsize=10, fontweight="bold", color=NAVY)
    ax1.grid(True, alpha=0.45)
    ax1.legend(loc="upper center", fontsize=7.0, frameon=True, facecolor="white", framealpha=0.95)

    # Subplot (b): Cơ chế chia sẻ dòng trong Hệ Lai (Peak Shaving)
    ax2.plot(t_ms, I_load * 1e3, color=SLATE, lw=1.6, linestyle=":", label="Tổng dòng tải $I_{\\mathrm{load}}$ (28 mA)")
    ax2.plot(t_ms, I_cap_hyb * 1e3, color=TEAL, lw=2.3, label="Dòng từ tụ đệm CAP-XX $I_{\\mathrm{cap}}$ (~99,9% đỉnh)")
    ax2.plot(t_ms, I_bat_hyb * 1e3, color=PURPLE, lw=2.4, label=r"Dòng từ pin màng mỏng $I_{\mathrm{bat}}$ ($\leq 0{,}20$ mA!)")
    ax2.axhline(0, color="#64748B", lw=0.8)

    ax2.annotate("Sau xung TX:\npin nạp bù êm cho tụ\n($I_{\\mathrm{bat}} \\approx 0{,}18$ mA)",
                 xy=(100, I_bat_hyb[1000]*1e3), xytext=(108, 12.5),
                 arrowprops=dict(arrowstyle="->", color=PURPLE, lw=1.2),
                 fontsize=7.8, color=NAVY, ha="center",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#F5F3FF", ec=PURPLE, lw=0.8))

    ax2.set_xlim(0, 140)
    ax2.set_ylim(-2.5, 39.5)
    ax2.set_yticks([0, 5, 10, 15, 20, 25, 30])
    ax2.set_xlabel("Thời gian (ms)", fontsize=9.5, fontweight="bold", color=NAVY)
    ax2.set_ylabel("Dòng điện (mA)", fontsize=9.5, fontweight="bold", color=NAVY)
    ax2.set_title("(b) San phẳng dòng đỉnh (Peak Shaving) trong Hệ Lai", fontsize=10, fontweight="bold", color=NAVY)
    ax2.grid(True, alpha=0.45)
    ax2.legend(loc="upper center", fontsize=7.4, frameon=True, facecolor="white", framealpha=0.95)

    plt.tight_layout(w_pad=2.0)
    out_path = os.path.join(FIG_DIR, "fig5_tx_burst_transient.pdf")
    fig.savefig(out_path)
    plt.close(fig)
    log(f"Đã xuất {out_path}")


if __name__ == "__main__":
    budget = compute_case_study_budget()
    make_fig1_ragone()
    make_fig2_self_discharge()
    make_fig3_aging_lifecycle()
    make_fig4_weekly_eno(budget)
    make_fig5_tx_burst_transient()

    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(log_lines) + "\n")
    print(f"\nHoàn tất! Báo cáo số liệu lưu tại: {REPORT_PATH}")

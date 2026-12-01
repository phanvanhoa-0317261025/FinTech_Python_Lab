from datetime import datetime, timedelta
import random


def tinh_ngay_dao_han(ngay_bat_dau, so_nam):
    # Xử lý cả trường hợp năm nhuận (ví dụ 29/02)
    try:
        return ngay_bat_dau.replace(year=ngay_bat_dau.year + so_nam)
    except ValueError:
        return ngay_bat_dau.replace(
            year=ngay_bat_dau.year + so_nam, day=28
        )


def mo_phong_huu_tri():
    print("=== TRÌNH MÔ PHỎNG KẾ HOẠCH HƯU TRÍ (MONTE CARLO) ===")

    # 1. Nhận đầu vào
    try:
        von_ban_dau = float(
            input("Nhập số vốn ban đầu (VNĐ, VD: 500000000): ")
            or "500000000"
        )
        so_nam = int(
            input("Nhập số năm dự kiến nghỉ hưu (VD: 20): ") or "20"
        )
    except ValueError:
        print("Dữ liệu không hợp lệ, sử dụng giá trị mặc định: 500 triệu, 20 năm.")
        von_ban_dau = 500_000_000
        so_nam = 20

    # 2. Thời điểm lập kế hoạch & ngày đáo hạn
    thoi_diem_lap = datetime.now()
    ngay_dao_han = tinh_ngay_dao_han(thoi_diem_lap, so_nam)

    # 3. Mô phỏng Monte Carlo với 10 kịch bản (-2% đến +12% mỗi năm)
    so_kich_ban = 10
    ket_qua_kich_ban = []

    for _ in range(so_kich_ban):
        tai_san = von_ban_dau
        for _ in range(so_nam):
            loi_suat_nam = random.uniform(-0.02, 0.12)
            tai_san *= 1 + loi_suat_nam
        ket_qua_kich_ban.append(tai_san)

    trung_binh = sum(ket_qua_kich_ban) / len(ket_qua_kich_ban)
    tot_nhat = max(ket_qua_kich_ban)
    te_nhat = min(ket_qua_kich_ban)

    # 4. In biên lai báo cáo ra màn hình
    print("\n" + "=" * 54)
    print("|          BIÊN LAI BÁO CÁO KẾ HOẠCH HƯU TRÍ         |")
    print("=" * 54)
    print(
        f"| Ngày lập kế hoạch : {thoi_diem_lap.strftime('%Y-%m-%d %H:%M:%S')}"
        f"     |"
    )
    print(f"| Vốn đầu tư ban đầu: {von_ban_dau:>24,.0f} VNĐ |")
    print(f"| Thời gian tích lũy: {so_nam:>24} năm |")
    print(
        f"| Ngày đáo hạn dự kiến: {ngay_dao_han.strftime('%Y-%m-%d')}"
        f"               |"
    )
    print("-" * 54)
    print("| KẾT QUẢ 10 KỊCH BẢN MONTE CARLO:                   |")
    for idx, gia_tri in enumerate(ket_qua_kich_ban, start=1):
        print(f"|   - Kịch bản {idx:02d}   : {gia_tri:>24,.0f} VNĐ |")
    print("-" * 54)
    print(f"| Trung bình tài sản: {trung_binh:>24,.0f} VNĐ |")
    print(f"| Kịch bản tốt nhất : {tot_nhat:>24,.0f} VNĐ |")
    print(f"| Kịch bản tệ nhất  : {te_nhat:>24,.0f} VNĐ |")
    print("=" * 54)


if __name__ == "__main__":
    mo_phong_huu_tri()
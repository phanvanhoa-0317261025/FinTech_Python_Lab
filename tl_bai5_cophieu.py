import random


def mo_phong_gia_fpt(gia_hien_tai=95_000, so_ngay=5):
    print(f"Giá cổ phiếu FPT ban đầu: {gia_hien_tai:,.0f} VNĐ")
    print("-" * 45)
    gia = gia_hien_tai
    for ngay in range(1, so_ngay + 1):
        # Biến động ngẫu nhiên trong khoảng [-7%, +7%]
        bien_dong = random.uniform(-0.07, 0.07)
        gia = gia * (1 + bien_dong)
        phan_tram = bien_dong * 100
        print(f"Ngày {ngay}: {gia:,.0f} VNĐ  (Biến động: {phan_tram:+.2f}%)")
if __name__ == "__main__":mo_phong_gia_fpt()

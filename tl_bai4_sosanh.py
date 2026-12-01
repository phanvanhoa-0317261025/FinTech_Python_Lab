import math


def so_sanh_dau_tu(von_goc=500_000_000, so_nam=3):
    # Phương án A: 7.5%/năm, lãi gộp hàng năm -> A = P * (1 + r)^t
        lai_suat_a = 0.075
        tien_a = von_goc * ((1+lai_suat_a) ** so_nam)

    # Phương án B: 7.4%/năm, lãi gộp liên tục -> A = P * exp(r * t)
        lai_suat_b = 0.074
        tien_b = von_goc * math.exp(lai_suat_b * so_nam)

        print(f"Số vốn ban đầu: {von_goc:,.0f} VNĐ | Thời gian: {so_nam} năm")
        print(f"- Phương án A (7.5%/năm, gộp hàng năm): {tien_a:,.0f} VNĐ")
        print(f"- Phương án B (7.4%/năm, gộp liên tục): {tien_b:,.0f} VNĐ")

        if tien_a > tien_b:

                                                chenh_lech = tien_a - tien_b
                                                print(f"=> Đề xuất: Chọn  Phương  án A (nhiều hơn Phương án B {chenh_lech:,.0f} VNĐ).")
        elif tien_b > tien_a:

            chenh_lech = tien_b - tien_a

            print(f"=> Đề xuất: Chọn Phương án B (nhiều hơn Phương án   {chenh_lech:,.0f} VNĐ).")
        else:
                                                     print("=> Đề xuất: Hai phương án cho kết quả bằng nhau.")
if __name__ == "__main__":
        so_sanh_dau_tu()

import time


def kiem_tra_timeout(nguong_cho_phep=2.0):
    # Lấy thời điểm bắt đầu giao dịch
    start_time = time.time()

    # Giả lập độ trễ hệ thống
    time.sleep(2.5)

    # Lấy thời điểm kết thúc giao dịch
    end_time = time.time()

    # Tính độ chênh lệch thời gian (giây)
    duration = end_time - start_time
    print(f"Thời gian xử lý giao dịch: {duration:.2f} giây")

    if duration > nguong_cho_phep:
        print("Cảnh báo: Giao dịch chậm!")
    else:
        print("Giao dịch hoàn tất trong thời gian cho phép.")


if __name__ == "__main__":
    kiem_tra_timeout()
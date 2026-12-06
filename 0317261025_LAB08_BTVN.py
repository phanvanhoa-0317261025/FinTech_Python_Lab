# Bài 1: Phân tích Danh mục Đầu tư
print("="*40)
print("Bai 1: Phân tích Danh mục Đầu tư")
tai_san =[
    150_000_000,  
    162_000_000,  
    158_000_000,  
    170_000_000,  
    175_000_000,  
    180_000_000,  
]
so_thang = len(tai_san)
trung_binh = sum(tai_san)/so_thang
tai_san_cao_nhat = max(tai_san)
thang_cao_nhat = tai_san.index(tai_san_cao_nhat)+1
tang_truong = tai_san[-1]-tai_san[0]

print(f"Tong so thang theo doi:{so_thang}")
print(f"Gia tri trung binh hang thang:{trung_binh:,.0f} VND")
print(f"Thang co tai san cao nhat: Thang {thang_cao_nhat} ({tai_san_cao_nhat:,} VND)")
print(f"Muc tang truong tai san (Thang 1 -> Thang 6): {tang_truong:+,} VND\n")


# Bài 2: Trích xuất Dữ liệu Chuỗi Thời gian bằng Slicing
print("="*40)
print("Bai 2: Trích xuất Dữ liệu Chuỗi Thời gian bằng Slicing")
vic_prices = [42000, 42500, 41800, 43000, 43500, 44000, 43800, 44500, 45000, 46000]
phien_dau = vic_prices[:4]
phien_cuoi = vic_prices[-4:]
phien_chan = vic_prices[::2]
tb_4_phien_cuoi = sum(phien_cuoi) / len(phien_cuoi)
tb_10_phien = sum(vic_prices) / len(vic_prices)

print(f"4 phiên đầu: {phien_dau}")
print(f"4 phiên cuối: {phien_cuoi}")
print(f"Phiên chỉ mục chẵn: {phien_chan}")
print(f"Giá trung bình 4 phiên gần nhất: {tb_4_phien_cuoi:,.2f}")
print(f"Giá trung bình toàn bộ 10 phiên: {tb_10_phien:,.2f}")

if tb_4_phien_cuoi > tb_10_phien:
    print("Kết luận: Giá trung bình 4 phiên gần nhất LỚN HƠN giá trung bình toàn bộ 10 phiên.")
elif tb_4_phien_cuoi < tb_10_phien:
    print("Kết luận: Giá trung bình 4 phiên gần nhất NHỎ HƠN giá trung bình toàn bộ 10 phiên.")
else:
    print("Kết luận: Giá trung bình 4 phiên gần nhất BẰNG giá trung bình toàn bộ 10 phiên.\n")


# Bài 3: Sửa lỗi Dữ liệu & Phát tín hiệu Cảnh báo (Mutability)
print("="*40)
print("Bai 3: Sửa lỗi Dữ liệu & Phát tín hiệu Cảnh báo (Mutability)")
vnm_prices = [68000, 68500, 0, 69000, 70000]  
vnm_prices[2] = 68200
vnm_prices[3:5] = [69500, 71000]

print(f"Danh sách giá VNM sau khi cập nhật: {vnm_prices}")

gia_muc_tieu = 70000
gia_phien_cuoi = vnm_prices[-1]

if gia_phien_cuoi >= gia_muc_tieu:
    print("CẢNH BÁO: Giá đã đạt mục tiêu Chốt lời!")
else:
    print("TIẾP TỤC NẮM GIỮ")
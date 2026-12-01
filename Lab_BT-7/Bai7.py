import datetime
import math
import random

def mo_phong_huu_tri():
    print("--- CHƯƠNG TRÌNH MÔ PHỎNG KẾ HOẠCH HƯU TRÍ ---")
    
    # 1. Nhận đầu vào từ người dùng
    von_ban_dau = float(input("Nhập số vốn ban đầu (triệu đồng, ví dụ 500): "))
    so_nam = int(input("Nhập số năm dự kiến nghỉ hưu (ví dụ 20): "))

    # 2. Tính thời gian hiện tại và ngày đáo hạn sổ hưu trí
    ngay_hien_tai = datetime.datetime.now()

    # Xử lý cộng thêm số năm (xử lý trường hợp ngày hiện tại là 29/02 năm nhuận)
    try:
        ngay_dao_han = ngay_hien_tai.replace(year=ngay_hien_tai.year + so_nam)
    except ValueError:
        ngay_dao_han = ngay_hien_tai.replace(year=ngay_hien_tai.year + so_nam, day=28)

    # 3. Thực hiện mô phỏng Monte Carlo với 10 kịch bản
    so_kich_ban = 10
    danh_sach_tai_san = []

    for _ in range(so_kich_ban):
        tai_san = von_ban_dau
        for _ in range(so_nam):
            # Lợi suất ngẫu nhiên mỗi năm từ -2% (-0.02) đến +12% (0.12)
            loi_suat = random.uniform(-0.02, 0.12)
            tai_san = tai_san * (1 + loi_suat)

        danh_sach_tai_san.append(tai_san)

    # Tìm tài sản thấp nhất và cao nhất, dùng math để làm tròn
    tai_san_thap_nhat = math.floor(min(danh_sach_tai_san) * 100) / 100
    tai_san_cao_nhat = math.ceil(max(danh_sach_tai_san) * 100) / 100

    # 4. In ra màn hình biên lai báo cáo
    print("\n" + "=" * 45)
    print("      BIÊN LAI BÁO CÁO KẾ HOẠCH HƯU TRÍ")
    print("=" * 45)
    print(f"Vốn đầu tư ban đầu  : {von_ban_dau:,.2f} triệu đồng")
    print(f"Thời gian đầu tư    : {so_nam} năm")
    print(f"Ngày lập kế hoạch   : {ngay_hien_tai.strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"Ngày đáo hạn hưu trí: {ngay_dao_han.strftime('%d/%m/%Y')}")
    print("-" * 45)
    print(f"Kịch bản thấp nhất  : {tai_san_thap_nhat:,.2f} triệu đồng")
    print(f"Kịch bản cao nhất   : {tai_san_cao_nhat:,.2f} triệu đồng")
    print("=" * 45)

if __name__ == "__main__":
  mo_phong_huu_tri()

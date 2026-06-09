don_hang =  [
    {
        "id": 'OD001',
        "name": 'Tran Minh Cuong',
        "gia_tri_tien": 1500000,
        "khoang_cach": 25,
        "chi_phi": 40000,
        "tong_tien": 1540000,
        "phan_loai": 'Duong dai'
    }
]

def hienthi_donhang():
    print(f"{'Mã đơn hàng':<8} | {'Tên':<20} | {'Giá trị tiền':<10} | {'khoảng cách':<10} | {'chi phí':<10} | {'Tổng tiền':<10} | {'phân loại'}")
    print('-' * 100)
    for dh in don_hang:
        print(f"{dh ['id']:<8} | {dh ['name']:<20} | {dh ['gia_tri_tien']:<10} | {dh ['khoang_cach']:<10} | {dh ['chi_phi']:<10} | {dh ['tong_tien']:<10} | {dh ['phan_loai']}")

def tiepnhan_donhang():
    id = input('Nhập mã đơn hàng mới: ')
    name = input('Nhập tên đơn hàng mới: ')
    gia_tri_tien = int(input('Nhập giá trị tiền mới: '))
    khoang_cach = int(input('Nhập khoảng cách mới: '))
    chi_phi = int(input('Nhập chi phí mới: '))
    tong_tien = gia_tri_tien + chi_phi
    
    
    if khoang_cach < 5:
        chi_phi = 15000 
    elif khoang_cach < 15:
        chi_phi = 25000 
    elif khoang_cach < 50:
        chi_phi = 40000 
    else:
        chi_phi = 80000 
   

    don_hang_moi = {
        "id" : id,
        "name": name,
        "gia_tri_tien" : gia_tri_tien,
        "khoang_cach": khoang_cach,
        "chi_phi": chi_phi,
        "tong_tien": tong_tien,
    }

    don_hang.append(don_hang_moi)
    print('Thêm đơn hàng thành công!')

def capnhat_thongtin():
    donhang_id = input('Nhập mã đơn hàng cần cập nhật: ')
    for dh in don_hang:
        if dh ['id'] == donhang_id:
            dh ['gia_tri_tien'] = int(input('Nhập giá trị tiền cần cập nhật:'))
            dh ['khoang_cach'] = int(input('Nhập khoảng cách mới: '))
            dh ['chi_phi'] =(input('Nhập chi phí mới: '))
 
def huy_donhang():
    donhang_id = input('Nhập mã đơn hàng cần xóa! ')
    found = False
    for dh in don_hang:
        if dh ['id'] == donhang_id:
            don_hang.remove(dh)
            print('xóa đơn hàng thành công!')
            found = True
            break
        if not found:
            print('Không tìm thấy đơn hàng! ')

def timkiem_donhang():
    donhang_id = input('Nhập đơn hàng cần tìm kiếm: ')
    for dh in don_hang:
        if dh['id'] == donhang_id:
            print('mã đơn hàng: ', dh['id'])
            print('name: ', dh['name'])
            print('gia_tri_tien: ', dh['gia_tri_tien'])
            print('khoang_cach: ', dh['khoang_cach'])
            print('chi_phi: ', dh['chi_phi'])
            print('tong_tien: ', dh['tong_tien'])
            print('phan_loai: ', dh['phan_loai'])
            break
        else:
            print('không tìm thấy đơn hàng')
    


while True:
    choice = input('''
=== QUẢN LÝ ĐƠN HÀNG ===
1. Hiển thị danh sách đơn
2. Tiếp nhận đơn hàng mới
3. Cập nhật thông tin giao hàng
4. Hủy đơn hàng
5. Tìm kiếm đơn hàng
6. Thống kê phân loại chuyển giao
7. Định phí vân truyển và tự động
8. Thoát trương trình
Mời bạn nhập lựa chọn (1-8):
''')
    
    match choice:
        case '1':
            hienthi_donhang()
        case "2":
            tiepnhan_donhang()
        case "3":
            capnhat_thongtin()
        case "4":
            huy_donhang()
        case '5':
            timkiem_donhang()
        case '8':
            print('Tạm biệt, kết thúc trương trình!')
            break
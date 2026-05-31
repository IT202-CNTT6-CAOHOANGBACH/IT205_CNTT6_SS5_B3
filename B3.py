so_phong = int(input("Nhập số lượng phòng học: "))
if so_phong <=0:
    print('nhap sai')
else:
    for i in range(1,so_phong+1):
        print(f'phòng thứ:{i}')
        so_hang = int(input(f'nhập số lượng hàng của phòng{i}:'))
        so_ghe = int(input(f'nhập số lượng ghế của phòng{i}:'))
        if so_hang<=0 or so_ghe<=0:
            print('quá nhỏ')
            continue
        elif so_hang >10 or so_ghe >10:
            print('qua lớn')
            break
        else:
            for j in range(so_hang):
                print('*'*so_ghe)

        
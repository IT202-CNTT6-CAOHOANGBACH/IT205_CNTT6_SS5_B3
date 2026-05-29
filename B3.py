# Hệ thống in sơ đồ chỗ học bằng ký tự *

# Nhập số lượng phòng học
room_count = int(input("Nhập số lượng phòng học: "))

# Edge case 1: số lượng phòng không hợp lệ
if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    # Duyệt từng phòng học
    for room in range(1, room_count + 1):
        print(f"\nPhòng học {room}")
        
        rows = int(input("Nhập số hàng ghế: "))
        cols = int(input("Nhập số ghế mỗi hàng: "))

        # Edge case 2: dữ liệu phòng học không hợp lệ
        if rows <= 0 or cols <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        # Edge case 3: phòng quá lớn
        if rows > 10 or cols > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        # In sơ đồ chỗ ngồi
        for r in range(rows):
            print("*" * cols)

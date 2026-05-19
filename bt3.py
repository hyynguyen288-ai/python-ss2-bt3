patient_name = str(input('Nhập họ và tên: '))
patient_age = int(input('Nhập tuổi: '))

patient_name = patient_name.strip()

if not patient_age.isdigit():
    print("LỖI: Tuổi ko hợp lệ")


    

if patient_name == '' and patient_age < 0 or patient_age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
else:
    if patient_age < 6:
        print("ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.")
    elif patient_age >= 80:
        print("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")
    else: 
        print("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")

name_patient = input('Họ và tên bệnh nhân: ')
age_patient = int(input('Tuổi của bệnh nhân: '))

if len(name_patient.strip()) == 0:
    print("LỖI: Tên không được để trống hoặc chỉ chứa dấu cách!")
    exit()


if age_patient < 0 or age_patient > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
elif age_patient > 80 :
    print("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")
elif age_patient > 6:
    print("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")
else:
    print("ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.")
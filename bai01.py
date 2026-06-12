'''
1. Phân tích lỗi
Lý do strip() và title() không thay đổi raw_diagnosis: Trong Python, String là kiểu dữ liệu bất biến (Immutable). Các phương thức như strip() hay title() không sửa đổi trực tiếp trên chuỗi gốc mà tạo ra một chuỗi mới hoàn toàn. Do không gán kết quả trả về vào biến, chuỗi ban đầu vẫn giữ nguyên.

Cú pháp gán biến đúng:
Ta cần gán lại giá trị mới cho biến: raw_diagnosis = raw_diagnosis.strip().title()

Cách extend() hoạt động với String:
Phương thức extend() nhận vào một Iterable (danh sách, chuỗi, tuple...) và thêm từng phần tử của Iterable đó vào cuối list. Khi truyền vào một chuỗi, Python coi chuỗi đó là một tập hợp các ký tự rời rạc, dẫn đến việc các ký tự như 'v', 'i', 'E', 'm' bị tách nhỏ và thêm vào list.

Phương thức thay thế:
Cần sử dụng append() để thêm nguyên vẹn cả chuỗi như một phần tử duy nhất vào cuối list.


'''
patient_diagnoses = ["Sốt Xuất Huyết"]

def add_diagnosis(raw_diagnosis, current_list):
    raw_diagnosis = raw_diagnosis.strip().title()
    current_list.append(raw_diagnosis)
    return current_list

new_diagnosis = "  viEm phE QUan  "

updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)
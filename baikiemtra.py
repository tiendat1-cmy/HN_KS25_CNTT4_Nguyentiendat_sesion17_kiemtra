student_list = [
    {
        "ID": "SV001",
        "name": "Nguyen Van A",
        "math_score": 8.5,
        "physics_score": 7.0,
        "chemistry": 9.0,
        "avg_score": 8.17,
        "hoc_luc": "Giỏi"
    }
]


def avg_score(math_score, physics_score, chemistry):
    return round((math_score + physics_score + chemistry) / 3, 2)


def rating(avg):
    if avg >= 8:
        return "Giỏi"
    elif avg >= 7:
        return "Khá"
    elif avg >= 5:
        return "Trung bình"
    else:
        return "Yếu"


def duplicate_id(student_id):
    for student in student_list:
        if student["ID"] == student_id:
            return student
    return None


def nhap_diem(monhoc):
    while True:
        try:
            score = float(input(f"Nhập điểm {monhoc}: "))
            if 0 <= score <= 10:
                return score
            else:
                print("Điểm phải từ 0 đến 10!")
        except:
            print("Vui lòng nhập số hợp lệ!")

def display_student(data):
    if len(data) == 0:
        print("Danh sách sinh viên đang rỗng!")
        return

    print("\n================ DANH SÁCH SINH VIÊN ================")

    print(
        f"{'STT':<5}"
        f"{'Mã SV':<10}"
        f"{'Họ tên':<25}"
        f"{'Toán':<10}"
        f"{'Lý':<10}"
        f"{'Hóa':<10}"
        f"{'TB':<10}"
        f"{'Học lực':<15}"
    )

    print("-" * 95)

    for stt, student in enumerate(data, start=1):
        print(
            f"{stt:<5}"
            f"{student['ID']:<10}"
            f"{student['name']:<25}"
            f"{student['math_score']:<10}"
            f"{student['physics_score']:<10}"
            f"{student['chemistry']:<10}"
            f"{student['avg_score']:<10}"
            f"{student['hoc_luc']:<15}"
        )

    print("-" * 95)

def add_student(student_list):

    while True:
        student_id = input("Nhập mã sinh viên: ").strip().upper()

        if student_id == "":
            print("Mã sinh viên không được để trống!")
            continue

        if duplicate_id(student_id):
            print("Mã sinh viên đã tồn tại!")
            continue

        break

    while True:
        name = input("Nhập tên sinh viên: ").strip().title()

        if name == "":
            print("Tên sinh viên không được để trống!")
            continue

        break

    toan = nhap_diem("Toán")
    ly = nhap_diem("Lý")
    hoa = nhap_diem("Hóa")

    tb = avg_score(toan, ly, hoa)
    hoc_luc = rating(tb)

    student = {
        "ID": student_id,
        "name": name,
        "math_score": toan,
        "physics_score": ly,
        "chemistry": hoa,
        "avg_score": tb,
        "hoc_luc": hoc_luc
    }

    student_list.append(student)

    print("Tiếp nhận sinh viên thành công!")


def update_student(student_list):

    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()

    student = duplicate_id(student_id)

    if student is None:
        print("Không tìm thấy sinh viên!")
        return

    print("Nhập điểm mới:")

    toan = nhap_diem("Toán")
    ly = nhap_diem("Lý")
    hoa = nhap_diem("Hóa")

    student["math_score"] = toan
    student["physics_score"] = ly
    student["chemistry"] = hoa

    student["avg_score"] = avg_score(toan, ly, hoa)
    student["hoc_luc"] = rating(student["avg_score"])

    print("Cập nhật thành công!")

def delete_student(student_list):

    student_id = input("Nhập mã sinh viên cần xóa: ").strip().upper()

    student = duplicate_id(student_id)

    if student is None:
        print("Không tìm thấy sinh viên!")
        return

    confirm = input("Bạn có chắc muốn xóa? (Y/N): ").upper()

    if confirm == "Y":
        student_list.remove(student)
        print("Xóa thành công!")
    else:
        print("Đã hủy thao tác.")


def search_student(student_list):

    keyword = input(
        "Nhập mã sinh viên hoặc tên sinh viên: "
    ).strip().lower()

    result = []

    for student in student_list:
        if (keyword == student["ID"].lower()
                or keyword in student["name"].lower()):
            result.append(student)

    if len(result) == 0:
        print("Không tìm thấy sinh viên!")
    else:
        display_student(result)


def statistic(student_list):

    gioi = 0
    kha = 0
    trung_binh = 0
    yeu = 0

    for student in student_list:

        if student["hoc_luc"] == "Giỏi":
            gioi += 1

        elif student["hoc_luc"] == "Khá":
            kha += 1

        elif student["hoc_luc"] == "Trung bình":
            trung_binh += 1

        else:
            yeu += 1

    print("\n===== THỐNG KÊ HỌC LỰC =====")
    print(f"Giỏi       : {gioi}")
    print(f"Khá        : {kha}")
    print(f"Trung bình : {trung_binh}")
    print(f"Yếu        : {yeu}")


def update_all_rating(student_list):

    for student in student_list:

        student["avg_score"] = avg_score(
            student["math_score"],
            student["physics_score"],
            student["chemistry"]
        )

        student["hoc_luc"] = rating(student["avg_score"])

    print("Đã cập nhật học lực toàn bộ sinh viên!")



def main():

    while True:

        print("""
========== RIKKEI EDUCATION ==========
1. Hiển thị danh sách sinh viên
2. Tiếp nhận sinh viên
3. Cập nhật kết quả học tập
4. Xóa sinh viên
5. Tìm kiếm sinh viên
6. Thống kê điểm TB
7. Phân loại học lực
8. Thoát
======================================
""")

        choice = input("Nhập lựa chọn của bạn: ")

        match choice:
            case "1":
                display_student(student_list)
            case "2":
                add_student(student_list)
            case "3":
                update_student(student_list)
            case "4":
                delete_student(student_list)
            case "5":
                search_student(student_list)
            case "6":
                statistic(student_list)
            case "7":
                update_all_rating(student_list)
            case "8":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

main()
from datetime import datetime


name = input('Nhập tên bệnh nhân: ')
yob = int(input("Nhập năm sinh: "))
sick_days = int(input("Nhập số ngày bị bệnh: "))
temperature = float(input("Nhập nhiệt độ cơ thể(°C): "))
price = float(input("Nhập chi phí khám: "))
age = datetime.now().year - yob
total_cost = price + price * 0.1

print("Nhập tên bệnh nhân:", name)
print("Nhập năm sinh:", yob)
print("Nhập số ngày bị bệnh:", sick_days)
print("Nhập nhiệt độ cơ thể(°C):", temperature)
print("Nhập chi phí khám:", price)

if name == "":
    print("Tên không được để trống")
    exit()

if yob < 1900 and yob > datetime.now().year:
    print("Tuổi không hợp lệ")
    exit()

if sick_days < 0:
    print("Số ngày bị bệnh không hợp lệ")
    exit()

if temperature < 30 and temperature > 45:
    print("Nhiệt độ không hợp lệ")
    exit()

if price < 0:
    print("Giá không hợp lệ")
    exit()



if temperature > 38 and sick_days > 3:
    status = "Nguy hiểm"
elif temperature > 38:
    status = "Sốt cao"
elif temperature > 37.5:
    status = "Sốt nhẹ"
else:
    status = "Bình thường"



if status == "Nguy hiểm":
    if age > 60:
        prioritize = "Cấp cứu"
    else:
        prioritize = "Ưu tiên cao"    
else:
    prioritize = "Bình thường"


evaluate = "Cao" if total_cost > 500000 else "Thấp"


print("--- Kết quả ---")
print("Tên:", name)
print("Tuổi:", age)
print("Nhiệt độ:", temperature)
print("Số ngày bệnh:", sick_days)
print()
print("Tình trạng:", status)
print("Mức độ ưu tiên:", prioritize)
print()
print("Tổng chi phí:", total_cost)
print("Mức chi phí:", evaluate)
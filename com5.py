def sum_of_squares(numbers):
    total = 0
    for n in numbers:
        total += n**2
    return total

# กำหนด list
nums = [50, 500, 5000]

# เรียกใช้งานฟังก์ชัน
result = sum_of_squares(nums)
print("ผลบวกกำลังสอง =", result)
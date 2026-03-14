import numpy as np
import random

def random_single_number():
    """สุ่มเลขตัวเดียว 1-100"""
    num = random.randint(1, 100)
    print(f"เลขสุ่ม 1 ตัว: {num}")
    return num

def random_multiple_numbers(n=10):
    """สุ่มเลข n ตัว 1-100"""
    numbers = [random.randint(1, 100) for _ in range(n)]
    print(f"\nเลขสุ่ม {n} ตัว (random module):")
    print(numbers)
    return numbers

def random_numpy(n=10):
    """สุ่มเลข n ตัว 1-100 โดยใช้ numpy"""
    numbers = np.random.randint(1, 101, size=n)
    print(f"\nเลขสุ่ม {n} ตัว (numpy):")
    print(numbers)
    print(f"ค่าเฉลี่ย: {np.mean(numbers):.2f}")
    print(f"ค่าต่ำสุด: {np.min(numbers)}")
    print(f"ค่าสูงสุด: {np.max(numbers)}")
    return numbers

def main():
    """ฟังกชันหลัก"""
    print("=== โปรแกรมสุ่มเลข 1-100 ===\n")
    
    # สุ่มเลขตัวเดียว
    random_single_number()
    
    # สุ่มเลข 10 ตัว
    random_multiple_numbers(10)
    
    # สุ่มเลข 20 ตัว โดยใช้ numpy
    random_numpy(20)

if __name__ == "__main__":
    main()

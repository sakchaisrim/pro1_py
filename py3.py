import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import sys
import io

# ตั้งค่า encoding UTF-8 สำหรับ output
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# ตั้งค่า font รองรับภาษาไทย
plt.rcParams['font.family'] = 'Tahoma'
plt.rcParams['axes.unicode_minus'] = False

def create_bar_chart_thai():
    """สร้างกราฟ bar chart พร้อมข้อมูลสุ่มและภาษาไทย"""
    
    # ชื่อเดือน
    months = ['มกราคม', 'กุมภาพันธ์', 'มีนาคม', 'เมษายน', 'พฤษภาคม', 'มิถุนายน',
              'กรกฎาคม', 'สิงหาคม', 'กันยายน', 'ตุลาคม', 'พฤศจิกายน', 'ธันวาคม']
    
    # สร้างข้อมูลสุ่ม (20-100)
    values = np.random.randint(20, 100, size=12)
    
    # สร้างกราฟ
    fig, ax = plt.subplots(figsize=(14, 7))
    bars = ax.bar(months, values, color='steelblue', edgecolor='navy', linewidth=1.2, alpha=0.8)
    
    # ตั้งชื่อและป้ายกำกับ
    ax.set_title('ข้อมูลยอดขายรายเดือน', fontsize=18, fontweight='bold', pad=20)
    ax.set_xlabel('เดือน', fontsize=13, fontweight='bold')
    ax.set_ylabel('ยอดขาย (หน่วย)', fontsize=13, fontweight='bold')
    
    # หมุนป้ายกำกับแกน x
    plt.xticks(rotation=45, ha='right', fontsize=11)
    plt.yticks(fontsize=11)
    
    # เพิ่ม grid
    ax.grid(axis='y', alpha=0.3, linestyle='--', linewidth=0.7)
    ax.set_axisbelow(True)
    
    # เพิ่มค่าบนแต่ละแท่ง
    for bar, value in zip(bars, values):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(value)}',
                ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    # ปรับระยะขอบ
    plt.tight_layout()
    
    # บันทึกกราฟ
    plt.savefig('bar_chart_thai.png', dpi=100, bbox_inches='tight')
    print("✓ กราฟถูกบันทึกเป็น bar_chart_thai.png\n")
    
    # พิมพ์ข้อมูลอนุกรม
    print("=" * 50)
    print("ข้อมูลยอดขายรายเดือน")
    print("=" * 50)
    for month, value in zip(months, values):
        bar = "█" * (value // 5)
        print(f"{month:12} : {value:3} {bar}")
    print("=" * 50)
    print(f"ค่าเฉลี่ย: {np.mean(values):.2f}")
    print(f"ค่าต่ำสุด: {np.min(values)} ({months[np.argmin(values)]})")
    print(f"ค่าสูงสุด: {np.max(values)} ({months[np.argmax(values)]})")
    print("=" * 50)

if __name__ == "__main__":
    create_bar_chart_thai()

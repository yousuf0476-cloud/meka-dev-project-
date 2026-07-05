import random
import time
import json 
import os

# دالة توليد البيانات (القلب المنطقي)
def generate_heart_rate():
    # نطاق النبض الطبيعي
    heart_rate = random.randint(70, 90) 
    data = {
        "heart_rate": heart_rate,
        "status": "normal" if 60 <= heart_rate <= 100 else "alert"
    }
    return data

def save_data(data):
    # 1. إذا كان الملف موجوداً، نقرأ محتواه أولاً
    if os.path.exists("data.json"):
        with open("data.json", "r") as f:
            try:
                all_data = json.load(f)
            except json.JSONDecodeError:
                all_data = [] # إذا كان الملف فارغاً أو تالفاً نبدأ من جديد
    else:
        all_data = []

    # 2. نضيف البيانات الجديدة إلى القائمة
    all_data.append(data)

    # 3. نحفظ الملف بالكامل من جديد بتنسيق مرتب
    with open("data.json", "w") as f:
        json.dump(all_data, f, indent=4)
print("--- بدء تشغيل نظام معكاز التقني ---")

# --- محرك التشغيل المستمر ---
while True:
    # 1. توليد البيانات
    current_data = generate_heart_rate()
    print(current_data)
    
    
    
    # 2. حفظ البيانات (هذا السطر هو الذي سيُنشئ الملف)
    save_data(current_data)
    
    # 3. تهدئة النظام (انتظار ثانية واحدة قبل النبضة التالية)
    time.sleep(1)
    

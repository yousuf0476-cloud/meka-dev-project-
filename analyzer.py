import json

def analyze_health_data():
    # 1. فتح وقراءة ملف البيانات
    try:
        with open("data.json", "r") as f:
            data = json.load(f)
            
        # نأخذ آخر 10 قراءات للتحليل (لتكون البيانات حديثة)
        recent_data = data[-10:] 
        
        # 2. حساب المتوسط
        heart_rates = [item['heart_rate'] for item in recent_data]
        average_hr = sum(heart_rates) / len(heart_rates)
        
        print(f"--- تقرير تحليل Mekaaz ---")
        print(f"متوسط نبضات القلب مؤخراً: {average_hr:.2f}")
        
        # 3. نظام التنبيه البسيط
        if average_hr > 100:
            print("تنبيه: نبضات القلب مرتفعة جداً!")
        elif average_hr < 60:
            print("تنبيه: نبضات القلب منخفضة جداً!")
        else:
            print("الحالة: نبضات القلب طبيعية.")
            
    except Exception as e:
        print("لا توجد بيانات كافية للتحليل حالياً، يرجى تشغيل المحاكي أولاً.")

# تشغيل التحليل
if __name__ == "__main__":
    analyze_health_data()
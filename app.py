import streamlit as st
import json
import pandas as pd

# 1. عنوان الصفحة
st.title("لوحة تحكم Mekaaz الصحية 💓")

# 2. دالة لجلب البيانات
def load_data():
    with open("data.json", "r") as f:
        data = json.load(f)
    return pd.DataFrame(data)

# 3. عرض المحتوى في الصفحة
try:
    df = load_data()
    st.write("### آخر قراءات نبضات القلب")
    # هذا السطر يرسم الرسم البياني
    st.line_chart(df['heart_rate']) 
except Exception as e:
    st.write("بانتظار بدء المحاكي لجمع البيانات...")
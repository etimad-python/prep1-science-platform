
import streamlit as st
import random
from science_data import questions as unit1
from unit2_data import unit2_questions as unit2
from unit3_data import unit3_questions as unit3
from unit4_data import unit4_questions as unit4

st.title("🔬 منصة اختبارات العلوم - الصف الأول الإعدادي")

# --- نظام الحماية وكود التفعيل ---
ACCESS_CODE = "SCI2026"  # يمكنكِ تغيير هذا الكود في أي وقت

entered_code = st.text_input("🔐 أدخل كود التفعيل للدخول إلى المنصة:", type="password")

if entered_code != ACCESS_CODE:
    st.warning("⚠️ هذه المنصة مخصصة للمشتركين فقط. للحصول على كود التفعيل تواصل مع أ/ اعتماد عبر واتساب: 01227125491XXXXXXXX")
    st.stop()
# ---------------------------------

student_name = st.text_input("اكتب اسمك الثلاثي هنا:")
units_map = {
    "الوحدة الأولى: المادة وتركيب الذرة": unit1,
    "الوحدة الثانية: مجالات القوى": unit2,
    "الوحدة الثالثة: الكائنات الحية وعملياتها": unit3,
    "الوحدة الرابعة: نظام (الأرض - الشمس - القمر)": unit4,
    "🌟 امتحان شامل على المنهج بالكامل": unit1 + unit2 + unit3 + unit4
}

selected_unit = st.selectbox("اختر الوحدة الدراسية:", list(units_map.keys()))
current_pool = units_map[selected_unit]

num = st.selectbox("اختر عدد أسئلة الاختبار:", [10, 20, 30, 50])

if st.button("🔄 بدء / تجديد الاختبار") or st.session_state.get("last_unit") != selected_unit or st.session_state.get("last_num") != num:
    st.session_state.quiz = random.sample(current_pool, min(num, len(current_pool)))
    st.session_state.last_unit = selected_unit
    st.session_state.last_num = num

with st.form("science_exam"):
    user_answers = []
    for index, item in enumerate(st.session_state.quiz):
        st.subheader(f"سؤال {index + 1} ({item['topic']})")
        choice = st.radio(item["q"], item["options"], index=None, key=f"q_{index}")
        user_answers.append(choice)
        st.divider()

    submitted = st.form_submit_button("✅ تسليم الإجابات وعرض النتيجة")

if submitted:
    score = 0
    for index, item in enumerate(st.session_state.quiz):
        if user_answers[index] == item["answer"]:
            score += 1
            st.success(f"سؤال {index + 1}: إجابة صحيحة! 👏")
        else:
            st.error(f"سؤال {index + 1}: خاطئة. الإجابة الصحيحة: {item['answer']}")

    name_display = student_name if student_name.strip() else "بطل العلوم"
    st.metric(f"🏆 نتيجة الطالب: {name_display}", f"{score} / {len(st.session_state.quiz)}")
import streamlit as st
import random
import pandas as pd
from science_data import questions as unit1
from unit2_data import unit2_questions as unit2
from unit3_data import unit3_questions as unit3
from unit4_data import unit4_questions as unit4

# 2. رابط ملف التحكم (Google Sheets CSV) - ضعي الرابط الذي نسختيه هنا
SHEET_CSV_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vTf6apkjNxjeLVI4SSxIWvN1QhwM_DOqPGpsLv2X66F3wuv7NLE7soJP7pcuq-sIm_raExHIns9IP9F/pub?output=csv"

TARGET_GRADE = "prep1_sci"

@st.cache_data(ttl=60)
def load_students_data():
    return pd.read_csv(SHEET_CSV_URL, dtype=str)

try:
    BACKUP_CODES = dict(st.secrets["valid_codes"])
except Exception:
    BACKUP_CODES = {}

st.title("🔬 منصة اختبارات العلوم - الصف الأول الإعدادي")
st.markdown("""
<style>

/* تكبير نص السؤال العلمي */
div[data-testid="stRadio"] > label p {
    font-size: 28px !important;
    font-weight: bold !important;
    line-height: 1.7 !important;
}

/* تكبير نص الاختيارات */
div[data-testid="stRadio"] div[role="radiogroup"] label p {
    font-size: 28px !important;
    line-height: 1.6 !important;
}

</style>
""", unsafe_allow_html=True)

# --- اختيار وضع الدخول (تجربة مجانية أو مشترك) ---
mode = st.radio(
    "اختر طريقة الدخول:",
    ["🎁 تجربة مجانية (3 أسئلة)", "🔐 دخول المشتركين (كود التفعيل)"],
    horizontal=True
)

subscriber_name = None

if mode == "🔐 دخول المشتركين (كود التفعيل)":
    entered_code = st.text_input("أدخل كود التفعيل الخاص بك:", type="password").strip()
    if not entered_code:
        st.info("أدخل كود الاشتراك لفتح الحصص المباشرة وبنك الأسئلة الكامل (4 وحدات + امتحانات شاملة).")
        st.stop()

    clean_code = entered_code.upper()
    zoom_link = ""
    zoom_time = "يُحدد قريباً"

    # البحث أولاً في Google Sheets
    try:
        df = load_students_data()
        df['code'] = df['code'].str.strip().str.upper()
        df['status'] = df['status'].str.strip().str.lower()
        df['grade'] = df['grade'].str.strip().str.lower()

        match = df[
            (df['code'] == clean_code) &
            (df['status'] == 'active') &
            (df['grade'] == TARGET_GRADE)
        ]
        if not match.empty:
            row = match.iloc[0]
            subscriber_name = row.get("name", "بطل العلوم")
            zoom_link = str(row.get("zoom_link", "")).strip()
            zoom_time = str(row.get("zoom_time", "يُحدد قريباً")).strip()
    except Exception:
        pass

    # التحقق من الأكواد الاحتياطية إذا لم يوجد في الشيت
    if subscriber_name is None and entered_code in BACKUP_CODES:
        subscriber_name = BACKUP_CODES[entered_code]
        zoom_time = "راجع جدول الحصص"

    if subscriber_name is None:
        st.warning("⚠️ كود التفعيل غير صحيح أو غير مخصص للصف الأول الإعدادي. للحصول على كود اشتراك خاص بك تواصل مع أ/ اعتماد عبر واتساب: 01212450623")
        st.stop()

    st.success(f"أهلاً بك يا {subscriber_name}! تم تفعيل اشتراكك بنجاح ✅")

    # عرض بطاقة حصة زووم المباشرة للمشتركين
    if zoom_link.startswith("http"):
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #0288d1 0%, #01579b 100%); padding: 18px; border-radius: 12px; text-align: center; margin: 15px 0; border: 2px solid #81d4fa;">
            <div style="color: #ffffff; font-size: 18px; font-weight: 700; margin-bottom: 10px;">
                🎥 حصص الشرح المباشر (Zoom) &nbsp;|&nbsp; 📅 الموعد: {zoom_time}
            </div>
            <a href="{zoom_link}" target="_blank" style="background-color: #1b5e20; color: #ffffff !important; padding: 10px 25px; border-radius: 8px; text-decoration: none; font-weight: 800; font-size: 17px; display: inline-block; border: 1px solid #a5d6a7;">
                📹 اضغط هنا للدخول إلى حصة زووم الآن
            </a>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.info(f"📅 **موعد حصة زووم القادمة:** {zoom_time} (سيتم تفعيل الرابط قبل الحصة بـ 10 دقائق)")

    is_demo = False
else:
    st.info("💡 أنت الآن في وضع التجربة المجانية (3 أسئلة فقط). لفتح جميع الوحدات والامتحانات الشاملة تواصل عبر واتساب: 01212450623")
    is_demo = True
# --------------------------------------------------

student_name = st.text_input("اكتب اسمك الثلاثي هنا:", value=subscriber_name or "")

if is_demo:
    selected_unit = "عينة مجانية - الوحدة الأولى"
    current_pool = unit1[:3]
    num = 3
else:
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

if (
    st.button("🔄 بدء / تجديد الاختبار")
    or st.session_state.get("last_unit") != selected_unit
    or st.session_state.get("last_num") != num
    or st.session_state.get("last_mode") != mode
):
    st.session_state.quiz = random.sample(current_pool, min(num, len(current_pool)))
    st.session_state.last_unit = selected_unit
    st.session_state.last_num = num
    st.session_state.last_mode = mode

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

    name_display = student_name if student_name.strip() else (subscriber_name or "بطل العلوم")
    st.metric(f"🏆 نتيجة الطالب: {name_display}", f"{score} / {len(st.session_state.quiz)}")

    if is_demo:
        st.warning("🌟 أعجبتك التجربة؟ اشترك الآن لفتح بنك الأسئلة الكامل (4 وحدات + امتحانات شاملة) عبر واتساب: 01212450623")

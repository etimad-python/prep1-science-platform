
import streamlit as st
import random
from science_data import questions as unit1
from unit2_data import unit2_questions as unit2
from unit3_data import unit3_questions as unit3
from unit4_data import unit4_questions as unit4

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
    font-size: 24px !important;
    line-height: 1.6 !important;
}

</style>
""", unsafe_allow_html=True)
# --- قائمة الأكواد السرية الخاصة بكل طالب ---
VALID_CODES = {
valid_codes]
"PREP1-101" = "أحمد محمد"
"PREP1-102" = "سارة محمود"
"PREP1-103" = "يوسف علي"
"PREP1-104" = "مريم خالد"
"VIP2026" = "مشترك مميز"
"93810" = "مشترك 1"
"24592" = "مشترك 2"
"13278" = "مشترك 3"
"46048" = "مشترك 4"
"42098" = "مشترك 5"
"39256" = "مشترك 6"
"28289" = "مشترك 7"
"23434" = "مشترك 8"
"98696" = "مشترك 9"
"81482" = "مشترك 10"
"21395" = "مشترك 11"
"87397" = "مشترك 12"
"65302" = "مشترك 13"
"14165" = "مشترك 14"
"13905" = "مشترك 15"
"22280" = "مشترك 16"
"38657" = "مشترك 17"
"40495" = "مشترك 18"
"76237" = "مشترك 19"
"88907" = "مشترك 20"
"13478" = "مشترك 21"
"83563" = "مشترك 22"
"36062" = "مشترك 23"
"95181" = "مشترك 24"
"81426" = "مشترك 25"
"64987" = "مشترك 26"
"38893" = "مشترك 27"
"68878" = "مشترك 28"
"87236" = "مشترك 29"
"46463" = "مشترك 30"
"10851" = "مشترك 31"
"30926" = "مشترك 32"
"65392" = "مشترك 33"
"54597" = "مشترك 34"
"46421" = "مشترك 35"
"30379" = "مشترك 36"
"38221" = "مشترك 37"
"54118" = "مشترك 38"
"23396" = "مشترك 39"
"22156" = "مشترك 40"
"59797" = "مشترك 41"
"22676" = "مشترك 42"
"57052" = "مشترك 43"
"55082" = "مشترك 44"
"89131" = "مشترك 45"
"44671" = "مشترك 46"
"15695" = "مشترك 47"
"70217" = "مشترك 48"
"80284" = "مشترك 49"
"26361" = "مشترك 50"
"59615" = "مشترك 51"
"20328" = "مشترك 52"
"82357" = "مشترك 53"
"48427" = "مشترك 54"
"92397" = "مشترك 55"
"91070" = "مشترك 56"
"57400" = "مشترك 57"
"85674" = "مشترك 58"
"35203" = "مشترك 59"
"19116" = "مشترك 60"
"16006" = "مشترك 61"
"96673" = "مشترك 62"
"39871" = "مشترك 63"
"47930" = "مشترك 64"
"20458" = "مشترك 65"
"40512" = "مشترك 66"
"23238" = "مشترك 67"
"59823" = "مشترك 68"
"46434" = "مشترك 69"
"69429" = "مشترك 70"
"93320" = "مشترك 71"
"57819" = "مشترك 72"
"31319" = "مشترك 73"
"58520" = "مشترك 74"
"56566" = "مشترك 75"
"37460" = "مشترك 76"
"97841" = "مشترك 77"
"44993" = "مشترك 78"
"99593" = "مشترك 79"
"94939" = "مشترك 80"
"19358" = "مشترك 81"
"89840" = "مشترك 82"
"93227" = "مشترك 83"
"32431" = "مشترك 84"
"80010" = "مشترك 85"
"42087" = "مشترك 86"
"31417" = "مشترك 87"
"70589" = "مشترك 88"
"59735" = "مشترك 89"
"45382" = "مشترك 90"
"93886" = "مشترك 91"
"83000" = "مشترك 92"
"38785" = "مشترك 93"
"99733" = "مشترك 94"
"52504" = "مشترك 95"
"17331" = "مشترك 96"
"40021" = "مشترك 97"
"14207" = "مشترك 98"
"51347" = "مشترك 99"
"62581" = "مشترك 100"
}

mode = st.radio(
    "اختر طريقة الدخول:",
    ["🎁 تجربة مجانية (3 أسئلة)", "🔐 دخول المشتركين (كود التفعيل)"],
    horizontal=True
)

if mode == "🔐 دخول المشتركين (كود التفعيل)":
    entered_code = st.text_input("أدخل كود التفعيل الخاص بك:", type="password").strip()
    if entered_code not in VALID_CODES:
        st.warning("⚠️ كود التفعيل غير صحيح. للحصول على كود اشتراك خاص بك تواصل مع أ/ اعتماد عبر واتساب: 01227125491")
        st.stop()
    
    st.success(f"أهلاً بك يا {VALID_CODES[entered_code]}! تم تفعيل اشتراكك بنجاح ✅")
    is_demo = False
else:
    st.info("💡 أنت الآن في وضع التجربة المجانية (3 أسئلة فقط). لفتح جميع الوحدات والامتحانات الشاملة تواصل عبر واتساب: 01227125491")
    is_demo = True
# --------------------------------------------------

student_name = st.text_input("اكتب اسمك الثلاثي هنا:")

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

    name_display = student_name if student_name.strip() else (VALID_CODES.get(entered_code, "بطل العلوم") if not is_demo else "بطل العلوم")
    st.metric(f"🏆 نتيجة الطالب: {name_display}", f"{score} / {len(st.session_state.quiz)}")

    if is_demo:
        st.warning("🌟 أعجبتك التجربة؟ اشترك الآن لفتح بنك الأسئلة الكامل (4 وحدات + امتحانات شاملة) عبر واتساب: 01227125491")

import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="الوكيل الذكي الشامل", page_icon="🤖", layout="wide")
st.title("🤖 الوكيل الذكي المستقل للمهندسين والطلاب (v1.0)")

with st.sidebar:
    st.header("🔑 إعداد الأمان")
    api_key = st.text_input("الصقي مفتاح Google AI Studio هنا:", type="password")
    st.divider()
    st.header("⚙️ وضع التشغيل")
    mode = st.radio(
        "اختر وضع عمل الوكيل:",
        ["🛠️ وضع المهندسين والأمن السيبراني", "🎓 وضع الطلاب والمنصات التعليمية"]
    )

if "المهندسين" in mode:
    st.subheader("فحص الأكواد، كشف الثغرات الأمنية، وتنظيم تقارير العملاء")
    sys_inst = "أنت مهندس برمجيات وخبير أمن سيبراني ومدير مشاريع محترف. افحص الكود أو الخطة، اكتشف الثغرات، قدم الحل الآمن، واكتب ملخصاً احترافياً للعميل."
    ph = "الصق الكود البرمجي هنا، أو اكتب تفاصيل المشروع المطلوب تنظيمه وفحصه..."
else:
    st.subheader("مساعد الدراسة الذكي، الشرح، وتوليد الاختبارات")
    sys_inst = "أنت معلم ذكي ومساعد أكاديمي. اشرح المفاهيم ببساطة، ساعد الطالب على فهم الحل خطوة بخطوة، وأنشئ أسئلة تدريبية مع إجاباتها."
    ph = "اكتب السؤال الدراسي، أو الصق نص الدرس اللي عايز تفهمه وتعمل عليه أسئلة..."

user_input = st.text_area("أعطِ الأمر للوكيل:", placeholder=ph, height=200)

if st.button("🚀 نفّذ المهمة الآن"):
    if not api_key.strip():
        st.error("⚠️ من فضلك الصقي مفتاح Google AI Studio في القائمة الجانبية (اضغطي على سهم >> في أعلى اليسار).")
    elif not user_input.strip():
        st.warning("⚠️ من فضلك اكتب أمراً أو نصاً ليبدأ الوكيل بالعمل.")
    else:
        with st.spinner("جاري التحليل والتنفيذ بذكاء..."):
            try:
                client = genai.Client(api_key=api_key.strip())
                res = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=user_input,
                    config=types.GenerateContentConfig(
                        system_instruction=sys_inst,
                        temperature=0.3
                    )
                )
                st.success("✅ تمت المهمة بنجاح!")
                st.markdown(res.text)
                st.download_button("📥 تحميل النتيجة كتقرير جاهز", data=res.text, file_name="agent_report.md")
            except Exception as e:
                st.error(f"❌ تعذر الاتصال: {e}")

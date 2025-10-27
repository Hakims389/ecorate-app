import streamlit as st
import random
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="EcoRate Final Demo", page_icon="🤖", layout="centered")

st.title("🌍 EcoRate – AI Smart Green Credit & Company Evaluation System")
st.markdown("""
Bu yekun versiya EcoRate-nin **AI əsaslı yaşıl kredit qiymətləndirmə** modelidir.  
Sistem hər şirkətin enerji, emissiya və iqtisadi göstəricilərini təhlil edir, fərdi şərh yaradır  
və bank üçün ümumi portfel tövsiyəsi təqdim edir.
""")

companies = ["GreenTech", "EcoBuild", "SolarPro"]

def generate_data():
    return {
        company: {
            "energy_efficiency": random.randint(50, 100),
            "emission_reduction": random.randint(40, 100),
            "economic_value": random.randint(30, 100)
        }
        for company in companies
    }

def calculate_scores(data):
    return {
        company: round(
            0.5 * data[company]["energy_efficiency"]
            + 0.3 * data[company]["emission_reduction"]
            + 0.2 * data[company]["economic_value"], 2
        )
        for company in companies
    }

def analyze_company(company, metrics, score):
    ee, em, ev = metrics["energy_efficiency"], metrics["emission_reduction"], metrics["economic_value"]
    comments = []
    suitability = 0

    if ee >= 85:
        comments.append("enerji səmərəliliyi çox yüksəkdir")
        suitability += 40
    elif ee >= 70:
        comments.append("enerji səmərəliliyi qənaətbəxşdir")
        suitability += 30
    else:
        comments.append("enerji səmərəliliyi zəifdir")
        suitability += 15

    if em >= 80:
        comments.append("emissiya azalması yüksək səviyyədədir")
        suitability += 30
    elif em >= 60:
        comments.append("emissiya azalması orta səviyyədədir")
        suitability += 20
    else:
        comments.append("emissiya azalması kifayət qədər deyil")
        suitability += 10

    if ev >= 75:
        comments.append("iqtisadi dayanıqlığı güclüdür")
        suitability += 30
    elif ev >= 50:
        comments.append("iqtisadi göstəriciləri qənaətbəxşdir")
        suitability += 20
    else:
        comments.append("iqtisadi dayanıqlığı zəifdir")
        suitability += 10

    total = min(100, suitability)
    if total >= 80:
        result = f"Şirkət yaşıl kredit üçün **yüksək uyğunluq** göstərir ({total}%)."
    elif total >= 60:
        result = f"Şirkət **qismən uyğundur** ({total}%). Əlavə ekoloji tədbirlər tövsiyə olunur."
    else:
        result = f"Şirkət **hazırda uyğun deyil** ({total}%). Enerji və emissiya göstəriciləri zəifdir."

    return f"{company} şirkətinin {', '.join(comments)}. {result}"

def bank_recommendation(scores):
    avg_score = sum(scores.values()) / len(scores)
    if avg_score >= 80:
        msg = "Bank portfeli **aşağı risklidir**. Yaşıl kredit həcmini artırmaq mümkündür ✅"
    elif avg_score >= 60:
        msg = "Bank portfeli **orta risklidir**. Limitləri qoruyub, balanslı strategiya davam etdirmək məsləhətdir ⚖️"
    else:
        msg = "Bank portfeli **yüksək risklidir**. Kredit həcmini azaltmaq və riskli şirkətləri yenidən qiymətləndirmək lazımdır ⚠️"
    return msg, avg_score

st.subheader("🏦 Bankın Yaşıl Kredit Büdcəsi")
budget = st.number_input("Ümumi büdcəni daxil edin (AZN):", min_value=100000, max_value=10_000_000, value=1_000_000, step=100000)

if st.button("🔁 Yenilə və Hesabla"):
    st.session_state["data"] = generate_data()
    st.session_state["scores"] = calculate_scores(st.session_state["data"])

if "data" not in st.session_state:
    st.session_state["data"] = generate_data()
    st.session_state["scores"] = calculate_scores(st.session_state["data"])

data = st.session_state["data"]
scores = st.session_state["scores"]

df = pd.DataFrame({
    "Şirkət": companies,
    "Enerji Səmərəliliyi": [data[c]["energy_efficiency"] for c in companies],
    "Emissiya Azalması": [data[c]["emission_reduction"] for c in companies],
    "İqtisadi Dəyər": [data[c]["economic_value"] for c in companies],
    "EcoRate Skoru": [scores[c] for c in companies]
})
st.dataframe(df)

fig, ax = plt.subplots()
colors = ["green" if s >= 80 else "gold" if s >= 60 else "red" for s in scores.values()]
ax.bar(scores.keys(), scores.values(), color=colors)
ax.set_ylim(0, 100)
ax.set_ylabel("EcoRate Skoru")
ax.set_title("Şirkətlərin Yaşıl Reytinqi")
st.pyplot(fig)

st.subheader("🧠 AI Şirkət Təhlilləri")
for company in companies:
    st.info(analyze_company(company, data[company], scores[company]))

st.subheader("💬 AI Bank Tövsiyəsi")
msg, avg = bank_recommendation(scores)
st.write(f"**Ümumi orta EcoRate skor:** {avg:.1f}")
st.success(msg)

best_company = max(scores, key=scores.get)
st.markdown(f"🏅 **Ən yüksək EcoRate skoruna malik şirkət:** {best_company} ({scores[best_company]} bal)")

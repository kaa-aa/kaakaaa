import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(layout="wide")
st.markdown("### 🎀 유카타 20·30대 귀여운 캐릭터 트렌드")

emo = {"남색": "🐰", "검정": "🐱", "보라": "🐻", "핑크": "🐷", "하늘": "🐳", "파랑": "🐬", "빨강": "🦊", "흰색": "🐣", "초록": "🐸", "무지": "🐻", "벚꽃": "🐰", "동백": "🦊", "모란": "🐱", "나비": "🦋", "창포": "🐸", "봉황": "🐣", "송죽매": "🐼", "부채": "🐨"}

d1 = pd.DataFrame({"항목": ["남색", "검정", "보라", "핑크", "하늘", "파랑", "빨강", "흰색", "초록"], "20대": [8, 5, 3, 8, 7, 4, 5, 2, 1], "30대": [12, 7, 6, 6, 5, 5, 4, 2, 2]})
d2 = pd.DataFrame({"항목": ["무지", "벚꽃", "동백", "모란", "나비", "창포", "봉황", "송죽매", "부채"], "20대": [9, 8, 7, 6, 4, 1, 1, 1, 1], "30대": [10, 8, 6, 6, 4, 2, 2, 2, 2]})
d3 = pd.DataFrame({"항목": ["남색", "검정", "파랑", "하늘", "보라", "흰색", "초록", "핑크", "빨강"], "20대": [14, 7, 6, 7, 3, 5, 2, 4, 2], "30대": [18, 8, 7, 6, 5, 4, 3, 2, 1]})

m = st.sidebar.radio("연도", ["2021년", "2025년"])
s = st.sidebar.multiselect("연령대", ["20대", "30대"], default=["20대", "30대"])

def plot(df, title):
    t = df.copy()
    t["합계"] = t[s].sum(axis=1)
    t = t.sort_values("합계", ascending=False)
    t["캐릭터"] = t["항목"].map(emo)
    ml = t.melt(["항목", "캐릭터", "합계"], s, "연령대", "수치")
    c1, c2 = st.columns([3, 2])
    with c1:
        b = alt.Chart(ml).encode(
            x=alt.X("수치:Q", scale=alt.Scale(padding=25)),
            y=alt.Y("항목:N", sort=t["항목"].tolist()),
            yOffset="연령대:N"
        )
        c = (b.mark_bar(size=16, cornerRadiusEnd=8).encode(
            color=alt.Color("연령대:N", scale=alt.Scale(range=["#FF9AA2", "#B5EAD7"]))
        ) + b.mark_text(align="left", dx=5, fontSize=16).encode(text="캐릭터:N")
        ).properties(title=title, height=480).interactive()
        st.altair_chart(c, use_container_width=True)
    with c2:
        st.dataframe(t[["캐릭터", "항목", "합계"] + s], hide_index=True, height=440)
    st.divider()

if s:
    if "2021" in m:
        plot(d1, "2021년 20·30대 색상")
        plot(d2, "2021년 20·30대 무늬")
    else: plot(d3, "2025년 20·30대 색상")

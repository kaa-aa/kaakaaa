import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(layout="wide")
st.markdown("### 👘 유카타 분석 (1929~1930 & 2021·2025)")

d1 = pd.DataFrame({"항목": ["남색", "검정", "보라", "핑크", "하늘", "파랑", "빨강", "흰색", "초록"], "20대": [8, 5, 3, 8, 7, 4, 5, 2, 1], "30대": [12, 7, 6, 6, 5, 5, 4, 2, 2], "40대": [10, 6, 6, 4, 4, 4, 3, 2, 2], "50대": [7, 4, 4, 2, 2, 2, 2, 1, 1], "60대": [4, 2, 3, 1, 1, 1, 1, 0, 1]})
d2 = pd.DataFrame({"항목": ["무지", "벚꽃", "동백", "모란", "나비", "창포", "봉황", "송죽매", "부채"], "20대": [9, 8, 7, 6, 4, 1, 1, 1, 1], "30대": [10, 8, 6, 6, 4, 2, 2, 2, 2], "40대": [7, 6, 5, 5, 2, 3, 2, 2, 2], "50대": [4, 4, 3, 3, 1, 2, 2, 2, 2], "60대": [2, 2, 2, 2, 1, 1, 1, 1, 1]})
d3 = pd.DataFrame({"항목": ["남색", "검정", "파랑", "하늘", "보라", "흰색", "초록", "핑크", "빨강"], "20대": [14, 7, 6, 7, 3, 5, 2, 4, 2], "30대": [18, 8, 7, 6, 5, 4, 3, 2, 1], "40대": [16, 6, 6, 4, 5, 3, 2, 1, 1], "50대": [11, 4, 4, 2, 3, 1, 1, 0, 0], "60대": [7, 2, 2, 1, 2, 1, 1, 0, 0]})
d4 = pd.DataFrame({"항목": ["모던도안", "화초무늬", "기하학풍", "쪽빛바탕", "백청대비"], "1929년": [45, 40, 35, 50, 45], "1930년": [55, 45, 45, 45, 50]})

st.markdown("""<svg width="0" height="0"><defs>
<pattern id="p0" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#4E79A7"/><path d="M0 8L8 0" stroke="#fff" stroke-width="2"/></pattern>
<pattern id="p1" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#F28E2B"/><circle cx="4" cy="4" r="2" fill="#fff"/></pattern>
<pattern id="p2" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#E15759"/><path d="M0 4H8M4 0V8" stroke="#fff" stroke-width="1.5"/></pattern>
<pattern id="p3" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#76B7B2"/><path d="M0 0L8 8M8 0L0 8" stroke="#fff" stroke-width="1.5"/></pattern>
<pattern id="p4" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#59A14F"/><rect x="2" y="2" width="4" height="4" fill="#fff"/></pattern>
</defs></svg>""", unsafe_allow_html=True)

m = st.sidebar.radio("선택", ["2021년", "2025년", "1929~1930년"])

def plot(df, title, cols, g="연령대"):
    t = df.copy()
    t["합계"] = t[cols].sum(axis=1)
    t = t.sort_values("합계", ascending=False)
    ml = t.melt(["항목", "합계"], cols, g, "수치")
    pats = [f"url(#p{i})" for i in range(len(cols))]
    c1, c2 = st.columns([3, 2])
    with c1:
        c = alt.Chart(ml).mark_bar(size=12).encode(
            x="수치:Q", y=alt.Y("항목:N", sort=t["항목"].tolist()), yOffset=f"{g}:N",
            color=alt.Color(f"{g}:N", scale=alt.Scale(domain=cols, range=pats))
        ).properties(title=title, height=620).interactive()
        st.altair_chart(c, use_container_width=True)
    with c2: st.dataframe(t[["항목", "합계"] + cols], hide_index=True, height=580)
    st.divider()

if "1929" in m:
    s = st.sidebar.multiselect("연도", ["1929년", "1930년"], default=["1929년", "1930년"])
    if s: plot(d4, "1929~1930년 무늬·색상", s, "연도")
else:
    s = st.sidebar.multiselect("연령대", ["20대", "30대", "40대", "50대", "60대"], default=["20대", "30대", "40대", "50대", "60대"])
    if s:
        if "2021" in m:
            plot(d1, "2021년 색상", s)
            plot(d2, "2021년 무늬", s)
        else: plot(d3, "202

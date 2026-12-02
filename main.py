import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(layout="wide")
st.markdown('''<style>
@keyframes tw{0%,100%{background-position:0 0;opacity:.65}50%{background-position:45px 60px;opacity:1}}
@keyframes fo{0%,70%{opacity:1;max-height:80px;margin-bottom:1rem}100%{opacity:0;max-height:0;margin-bottom:0;overflow:hidden}}
.it{animation:fo 3.5s forwards;font-size:1.75rem;font-weight:600}
[data-testid="stAppViewContainer"]{background:radial-gradient(circle,#FFF 50%,#FF85A1 100%)!important}
[data-testid="stMain"]>div:first-child{position:relative;max-width:100%!important;padding:2rem 3rem 5rem!important;min-height:100vh!important}
[data-testid="stMain"]>div:first-child::before{content:"";position:absolute;inset:0;pointer-events:none;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='350' height='350'%3E%3Ctext x='20' y='40' fill='%23FF85A1' font-size='14'%3E✦%3C/text%3E%3Ctext x='180' y='30' fill='%23FFD166' font-size='10'%3E★%3C/text%3E%3Ctext x='300' y='70' fill='%23FFF' font-size='16'%3E✧%3C/text%3E%3Ctext x='90' y='130' fill='%23FFD166' font-size='13'%3E✦%3C/text%3E%3Ctext x='250' y='160' fill='%23FF85A1' font-size='9'%3E★%3C/text%3E%3Ctext x='40' y='240' fill='%23FFF' font-size='15'%3E✦%3C/text%3E%3Ctext x='140' y='270' fill='%23FF85A1' font-size='11'%3E✧%3C/text%3E%3Ctext x='310' y='220' fill='%23FFD166' font-size='15'%3E★%3C/text%3E%3C/svg%3E");animation:tw 5s ease-in-out infinite}
</style>''', unsafe_allow_html=True)

if "ok" not in st.session_state:
    st.session_state.ok = 1
    st.markdown('<div class="it">👘 유카타 색상 비교 (2021년 vs 2025년)</div>', unsafe_allow_html=True)

e = {"20대":"🐰","30대":"🐱","40대":"🐻","50대":"🦊","60대":"🐼"}
d1 = pd.DataFrame({"항목":["남색","검정","보라","핑크","하늘","파랑","빨강","흰색","초록"],"20대":[8,5,3,8,7,4,5,2,1],"30대":[12,7,6,6,5,5,4,2,2],"40대":[10,6,6,4,4,4,3,2,2],"50대":[7,4,4,2,2,2,2,1,1],"60대":[4,2,3,1,1,1,1,0,1]})
d3 = pd.DataFrame({"항목":["남색","검정","파랑","하늘","보라","흰색","초록","핑크","빨강"],"20대":[14,7,6,7,3,5,2,4,2],"30대":[18,8,7,6,5,4,3,2,1],"40대":[16,6,6,4,5,3,2,1,1],"50대":[11,4,4,2,3,1,1,0,0],"60대":[7,2,2,1,2,1,1,0,0]})
s = st.sidebar.multiselect("연령대 선택", ["20대","30대","40대","50대","60대"], default=["20대","30대","40대","50대","60대"])

def chart(df, tit, cols):
    t = df.copy()
    t["합계"] = t[cols].sum(axis=1)
    t = t.sort_values("합계", ascending=False)
    ml = t.melt(["항목","합계"], cols, "연령대", "수치")
    mx = max(ml["수치"].max(), 1)
    ml["띠"] = ml.apply(lambda r: e[r["연령대"]] * int(round(r["수치"] * (35 / mx))), axis=1)
    b = alt.Chart(ml).encode(x=alt.X("수치:Q", scale=alt.Scale(domain=[0, mx])), y=alt.Y("항목:N", sort=t["항목"].tolist(), title=None), yOffset=alt.YOffset("연령대:N", sort=cols))
    tp = b.mark_bar(size=10, opacity=0.65, stroke="#fff", strokeDash=[3,2]).encode(color=alt.Color("연령대:N", scale=alt.Scale(domain=cols, range=["#FF9AA2","#FFDAC1","#B5EAD7","#C7CEEA","#E2F0CB"][:len(cols)])))
    tx = b.mark_text(align="right", dx=-2, size=9, baseline="middle").encode(x="수치:Q", text="띠:N")
    return (tp + tx).properties(title=tit, height=480, background="transparent").interactive(), t

if s:
    c1, t1 = chart(d1, "2021년 색상", s)
    c2, t2 = chart(d3, "2025년 색상", s)
    a, b = st.columns(2)
    a.altair_chart(c1, use_container_width=True)
    b.altair_chart(c2, use_container_width=True)
    st.divider()
    st.markdown("### 📊 연도별 색상 데이터 비교")
    a, b = st.columns(2)
    a.dataframe(t1[["항목","합계"] + s], hide_index=True)
    b.dataframe(t2[["항목","합계"] + s], hide_index=True)

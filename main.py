import streamlit as st
import pandas as pd
import altair as alt
import base64

st.set_page_config(layout="wide")

def get_img(path):
    try:
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except Exception:
        return ""

img_b64 = get_img("yukata.png")
img_html = (
    f'<img src="data:image/png;base64,{img_b64}" class="lady">'
    if img_b64 else ""
)

st.markdown(f'''<style>
@keyframes tw{{
  0%,100%{{background-position:0 0;opacity:.7}}
  50%{{background-position:45px 60px;opacity:1}}
}}
@keyframes pop{{
  0%{{opacity:0;transform:translate(-50%,-50%) scale(.8)}}
  15%,75%{{opacity:1;transform:translate(-50%,-50%) scale(1)}}
  100%{{opacity:0;transform:translate(-50%,-50%) scale(1.1);
  visibility:hidden}}
}}
@keyframes walk{{
  0%{{right:-250px;opacity:0}}
  10%,90%{{opacity:.55}}
  100%{{right:105%;opacity:0}}
}}
.yk,.yk2{{
  position:fixed;top:45%;left:50%;transform:translate(-50%,-50%);
  font-size:4.2rem;font-weight:800;color:#FF5D8F;white-space:nowrap;
  text-shadow:0 4px 20px rgba(255,133,161,.6);z-index:9999;
  pointer-events:none;opacity:0
}}
.yk{{animation:pop 2.5s ease-in-out .2s forwards}}
.yk2{{animation:pop 2.5s ease-in-out 2.8s forwards}}
.lady{{
  position:fixed;bottom:10px;right:-250px;height:360px;
  z-index:0;pointer-events:none;mix-blend-mode:multiply;
  animation:walk 14s linear infinite
}}
[data-testid="stAppViewContainer"]{{
  background:radial-gradient(circle,#FFF 50%,#FF85A1 100%)!important
}}
[data-testid="stMain"]>div:first-child{{
  position:relative;max-width:100%!important;
  padding:2rem 3rem 5rem!important;min-height:100vh!important
}}
[data-testid="stMain"]>div:first-child::before{{
  content:"";position:absolute;inset:0;pointer-events:none;
  background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='360' height='360'%3E%3Ctext x='20' y='45' font-size='22'%3E👘%3C/text%3E%3Ctext x='185' y='35' fill='%23FFD166' font-size='12'%3E✦%3C/text%3E%3Ctext x='290' y='85' font-size='24'%3E👘%3C/text%3E%3Ctext x='95' y='145' fill='%23FF85A1' font-size='13'%3E✧%3C/text%3E%3Ctext x='45' y='265' font-size='22'%3E👘%3C/text%3E%3Ctext x='305' y='275' font-size='19'%3E👘%3C/text%3E%3Cg transform='translate(175,160) scale(0.55)'%3E%3Cpath d='M25,15 Q40,2 55,15 Q75,8 85,22 Q105,25 98,42 Q108,65 102,82 Q55,88 12,82 Q5,65 15,42 Q5,25 25,15Z' fill='%23B892D6' opacity='.85'/%3E%3Ccircle cx='42' cy='36' r='2.3' fill='%23222'/%3E%3Ccircle cx='68' cy='38' r='2.3' fill='%23222'/%3E%3Cpath d='M36,46 Q55,53 74,47' stroke='%23222' stroke-width='2' fill='none' stroke-linecap='round'/%3E%3C/g%3E%3C/svg%3E");
  animation:tw 5s ease-in-out infinite
}}
</style>{img_html}''', unsafe_allow_html=True)

if "ok" not in st.session_state:
    st.session_state.ok = 1
    st.markdown(
        '<div class="yk">👘 유카타</div>'
        '<div class="yk2">📊 데이터 비교</div>',
        unsafe_allow_html=True
    )

st.markdown("### 👘 유카타 색상 비교 (2021년 vs 2025년)")

e = {"20대":"🐰","30대":"🐱","40대":"🐻","50대":"🦊","60대":"🐼"}
d1 = pd.DataFrame({
    "항목":["남색","검정","보라","핑크","하늘","파랑","빨강","흰색","초록"],
    "20대":[8,5,3,8,7,4,5,2,1],"30대":[12,7,6,6,5,5,4,2,2],
    "40대":[10,6,6,4,4,4,3,2,2],"50대":[7,4,4,2,2,2,2,1,1],
    "60대":[4,2,3,1,1,1,1,0,1]
})
d3 = pd.DataFrame({
    "항목":["남색","검정","파랑","하늘","보라","흰색","초록","핑크","빨강"],
    "20대":[14,7,6,7,3,5,2,4,2],"30대":[18,8,7,6,5,4,3,2,1],
    "40대":[16,6,6,4,5,3,2,1,1],"50대":[11,4,4,2,3,1,1,0,0],
    "60대":[7,2,2,1,2,1,1,0,0]
})
cs = ["20대","30대","40대","50대","60대"]
s = st.sidebar.multiselect("연령대 선택", cs, default=cs)

def chart(df, tit, cols):
    t = df.copy()
    t["합계"] = t[cols].sum(axis=1)
    t = t.sort_values("합계", ascending=False)
    ml = t.melt(["항목","합계"], cols, "연령대", "수치")
    mx = max(ml["수치"].max(), 1)
    ml["띠"] = ml.apply(
        lambda r: e[r["연령대"]] * int(round(r["수치"] * (35 / mx))),
        axis=1
    )
    b = alt.Chart(ml).encode(
        x=alt.X("수치:Q", scale=alt.Scale(domain=[0, mx])),
        y=alt.Y("항목:N", sort=t["항목"].tolist(), title=None),
        yOffset=alt.YOffset("연령대:N", sort=cols)
    )
    rng = ["#FF9AA2","#FFDAC1","#B5EAD7","#C7CEEA","#E2F0CB"][:len(cols)]
    tp = b.mark_bar(
        size=10, opacity=0.65, stroke="#fff", strokeDash=[3,2]
    ).encode(color=alt.Color("연령대:N", scale=alt.Scale(domain=cols, range=rng)))
    tx = b.mark_text(
        align="right", dx=-2, size=9, baseline="middle"
    ).encode(x="수치:Q", text="띠:N")
    return (tp + tx).properties(
        title=tit, height=480, background="transparent"
    ).interactive(), t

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

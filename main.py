import streamlit as st
import pandas as pd
import altair as alt
import base64
import glob

st.set_page_config(layout="wide")

def get_img():
    files = (
        glob.glob("*.png") + glob.glob("*.jpg")
        + glob.glob("*.jpeg") + glob.glob("*.webp")
    )
    if not files:
        return ""
    with open(files[0], "rb") as f:
        return base64.b64encode(f.read()).decode()

b64 = get_img()
lady_css = ""
if b64:
    lady_css = f'''
    [data-testid="stMain"]::after{{
      content:"";position:fixed;bottom:10px;right:-250px;
      width:240px;height:360px;pointer-events:none;z-index:1;
      background:url("data:image/png;base64,{b64}") no-repeat center/contain;
      mix-blend-mode:multiply;animation:walk 14s linear infinite
    }}'''
else:
    st.sidebar.warning("폴더(GitHub)에 사진 파일을 올려주세요!")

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
  10%,90%{{opacity:.65}}
  100%{{right:105%;opacity:0}}
}}
.yk{{
  position:fixed;top:45%;left:50%;transform:translate(-50%,-50%);
  font-size:4.5rem;font-weight:800;color:#FF5D8F;
  text-shadow:0 4px 20px rgba(255,133,161,.6);z-index:9999;
  pointer-events:none;animation:pop 3s ease-in-out .3s forwards;opacity:0
}}
{lady_css}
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
</style>''', unsafe_allow_html=True)

if "ok" not in st.session_state:
    st.session_state.ok = 1
    st.markdown('<div class="yk">👘 유카타</div>', unsafe_allow_html=True)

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
    t

import streamlit as st
import pandas as pd
import altair as alt
import streamlit.components.v1 as components

st.set_page_config(layout="wide")

lady_svg = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 220'%3E%3Ccircle cx='60' cy='38' r='22' fill='%233B2820'/%3E%3Ccircle cx='60' cy='20' r='10' fill='%233B2820'/%3E%3Ccircle cx='70' cy='22' r='4' fill='%23FF5D8F'/%3E%3Ccircle cx='60' cy='42' r='16' fill='%23FFE5D9'/%3E%3Ccircle cx='54' cy='41' r='2' fill='%23222'/%3E%3Ccircle cx='66' cy='41' r='2' fill='%23222'/%3E%3Cpath d='M56,48 Q60,52 64,48' stroke='%23E63946' stroke-width='1.5' fill='none'/%3E%3Cpath d='M36,64 L84,64 L92,195 L28,195 Z' fill='%23FFC2D1'/%3E%3Cpath d='M48,64 L60,82 L72,64' fill='none' stroke='%23FFF' stroke-width='4'/%3E%3Cpath d='M22,66 L38,66 L38,125 L22,125 Z' fill='%23FFB3C6'/%3E%3Cpath d='M82,66 L98,66 L98,125 L82,125 Z' fill='%23FFB3C6'/%3E%3Crect x='34' y='96' width='52' height='22' rx='3' fill='%23E63946'/%3E%3Cpath d='M52,107 L68,107' stroke='%23FFD166' stroke-width='3'/%3E%3Ccircle cx='45' cy='150' r='5' fill='%23FF5D8F' opacity='.7'/%3E%3Ccircle cx='72' cy='170' r='6' fill='%23FF5D8F' opacity='.7'/%3E%3Cellipse cx='48' cy='202' rx='8' ry='4' fill='%23333'/%3E%3Cellipse cx='72' cy='202' rx='8' ry='4' fill='%23333'/%3E%3C/svg%3E"

intro_svg = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 380 230'%3E%3Cg transform='translate(5,10)'%3E%3Ccircle cx='60' cy='38' r='22' fill='%233B2820'/%3E%3Ccircle cx='60' cy='20' r='10' fill='%233B2820'/%3E%3Ccircle cx='70' cy='22' r='4' fill='%23FF5D8F'/%3E%3Ccircle cx='60' cy='42' r='16' fill='%23FFE5D9'/%3E%3Ccircle cx='54' cy='41' r='2' fill='%23222'/%3E%3Ccircle cx='66' cy='41' r='2' fill='%23222'/%3E%3Cpath d='M56,48 Q60,52 64,48' stroke='%23E63946' stroke-width='1.5' fill='none'/%3E%3Cpath d='M36,64 L84,64 L92,195 L28,195 Z' fill='%23FFC2D1'/%3E%3Cpath d='M48,64 L60,82 L72,64' fill='none' stroke='%23FFF' stroke-width='4'/%3E%3Cpath d='M22,66 L38,66 L38,125 L22,125 Z' fill='%23FFB3C6'/%3E%3Cpath d='M82,66 L98,66 L98,125 L82,125 Z' fill='%23FFB3C6'/%3E%3Crect x='34' y='96' width='52' height='22' rx='3' fill='%23E63946'/%3E%3Cpath d='M52,107 L68,107' stroke='%23FFD166' stroke-width='3'/%3E%3Ccircle cx='45' cy='150' r='5' fill='%23FF5D8F' opacity='.7'/%3E%3Ccircle cx='72' cy='170' r='6' fill='%23FF5D8F' opacity='.7'/%3E%3Cellipse cx='48' cy='202' rx='8' ry='4' fill='%23333'/%3E%3Cellipse cx='72' cy='202' rx='8' ry='4' fill='%23333'/%3E%3C/g%3E%3Cg transform='translate(115,18)'%3E%3Cpath d='M25,10 H245 Q260,10 260,25 V65 Q260,80 245,80 H45 L15,92 L25,72 V25 Q25,10 40,10 Z' fill='%23FFF' stroke='%23FF5D8F' stroke-width='3.5'/%3E%3Ctext x='142' y='52' text-anchor='middle' font-size='21' font-weight='800' fill='%23FF5D8F' font-family='sans-serif'%3E데이터 비교해볼까?%3C/text%3E%3C/g%3E%3C/svg%3E"

bell_svg = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='150'%3E%3Cg transform='translate(20,0)'%3E%3Cline x1='30' y1='0' x2='30' y2='18' stroke='%23E63946' stroke-width='1.5'/%3E%3Cpath d='M12,42 Q12,18 30,18 Q48,18 48,42 Q48,54 42,58 L18,58 Q12,54 12,42 Z' fill='%23FF4D6D' fill-opacity='.65' stroke='%23D90429' stroke-width='1.5'/%3E%3Ccircle cx='30' cy='38' r='6' fill='%23FFF' opacity='.85'/%3E%3Ccircle cx='30' cy='38' r='2.5' fill='%23E63946'/%3E%3Cline x1='30' y1='58' x2='30' y2='74' stroke='%23D90429' stroke-width='1.2'/%3E%3Ccircle cx='30' cy='66' r='2.5' fill='%23FF758F'/%3E%3Crect x='22' y='74' width='16' height='46' rx='1' fill='%23E63946' opacity='.9'/%3E%3Ccircle cx='27' cy='108' r='2' fill='%23FFF' opacity='.7'/%3E%3Ccircle cx='33' cy='114' r='1.5' fill='%23FFF' opacity='.7'/%3E%3C/g%3E%3Cg transform='translate(125,0) scale(0.82)'%3E%3Cline x1='30' y1='0' x2='30' y2='18' stroke='%23E63946' stroke-width='1.5'/%3E%3Cpath d='M12,42 Q12,18 30,18 Q48,18 48,42 Q48,54 42,58 L18,58 Q12,54 12,42 Z' fill='%23FF4D6D' fill-opacity='.65' stroke='%23D90429' stroke-width='1.5'/%3E%3Ccircle cx='30' cy='38' r='6' fill='%23FFF' opacity='.85'/%3E%3Ccircle cx='30' cy='38' r='2.5' fill='%23E63946'/%3E%3Cline x1='30' y1='58' x2='30' y2='74' stroke='%23D90429' stroke-width='1.2'/%3E%3Ccircle cx='30' cy='66' r='2.5' fill='%23FF758F'/%3E%3Crect x='22' y='74' width='16' height='46' rx='1' fill='%23E63946' opacity='.9'/%3E%3Ccircle cx='27' cy='108' r='2' fill='%23FFF' opacity='.7'/%3E%3Ccircle cx='33' cy='114' r='1.5' fill='%23FFF' opacity='.7'/%3E%3C/g%3E%3C/svg%3E"

st.markdown(f'''<style>
@keyframes tw{{0%,100%{{background-position:0 0;opacity:.7}}50%{{background-position:45px 60px;opacity:1}}}}
@keyframes sway{{0%,100%{{transform:rotate(-3.5deg)}}50%{{transform:rotate(3.5deg)}}}}
@keyframes seq{{0%{{content:"👘 유카타";opacity:0;transform:translate(-50%,-50%) scale(.8)}}7%,26%{{content:"👘 유카타";opacity:1;transform:translate(-50%,-50%) scale(1)}}32%{{content:"👘 유카타";opacity:0;transform:translate(-50%,-50%) scale(1.1)}}35%{{content:"📊 데이터 비교";opacity:0;transform:translate(-50%,-50%) scale(.8)}}42%,60%{{content:"📊 데이터 비교";opacity:1;transform:translate(-50%,-50%) scale(1)}}66%{{content:"📊 데이터 비교";opacity:0;transform:translate(-50%,-50%) scale(1.1)}}69%{{content:"✨ 해보자";opacity:0;transform:translate(-50%,-50%) scale(.8)}}76%,93%{{content:"✨ 해보자";opacity:1;transform:translate(-50%,-50%) scale(1)}}100%{{content:"✨ 해보자";opacity:0;transform:translate(-50%,-50%) scale(1.1);visibility:hidden}}}}
@keyframes introL{{0%{{opacity:0;transform:translateX(-40px) scale(.9)}}12%,80%{{opacity:1;transform:translateX(0) scale(1)}}100%{{opacity:0;transform:translateX(-20px) scale(.95);visibility:hidden}}}}
@keyframes walk{{0%{{right:-180px;opacity:0}}8%,92%{{opacity:.85}}100%{{right:105%;opacity:0}}}}
[data-testid="stAppViewContainer"]::before{{content:"";position:fixed;bottom:25px;left:280px;width:430px;height:260px;pointer-events:none;z-index:99998;background:url("{intro_svg}") no-repeat left bottom/contain;animation:introL 6.5s ease-in-out forwards}}
[data-testid="stAppViewContainer"]::after{{content:"👘 유카타";position:fixed;top:45%;left:50%;transform:translate(-50%,-50%);font-size:4.2rem;font-weight:800;color:#FF5D8F;white-space:nowrap;pointer-events:none;text-shadow:0 4px 20px rgba(255,133,161,.7);z-index:99999;animation:seq 7.2s ease-in-out forwards}}
[data-testid="stMain"]::before{{content:"";position:fixed;top:-5px;left:-2%;width:104%;height:150px;pointer-events:none;z-index:2;background:url("{bell_svg}") repeat-x top left;transform-origin:top center;animation:sway 3.2s ease-in-out infinite}}
[data-testid="stMain"]::after{{content:"";position:fixed;bottom:15px;right:-180px;width:150px;height:270px;pointer-events:none;z-index:1;background:url("{lady_svg}") no-repeat center/contain;animation:walk 14s linear infinite}}
[data-testid="stAppViewContainer"]{{background:radial-gradient(circle,#FFF 50%,#FF85A1 100%)!important}}
[data-testid="stMain"]>div:first-child{{position:relative;max-width:100%!important;padding:4.5rem 3rem 5rem!important;min-height:100vh!important}}
[data-testid="stMain"]>div:first-child::before{{content:"";position:absolute;inset:0;pointer-events:none;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='360' height='360'%3E%3Ctext x='20' y='45' font-size='22'%3E👘%3C/text%3E%3Ctext x='185' y='35' fill='%23FFD166' font-size='12'%3E✦%3C/text%3E%3Ctext x='290' y='85' font-size='24'%3E👘%3C/text%3E%3Ctext x='95' y='145' fill='%23FF85A1' font-size='13'%3E✧%3C/text%3E%3Ctext x='45' y='265' font-size='22'%3E👘%3C/text%3E%3Ctext x='305' y='275' font-size='19'%3E👘%3C/text%3E%3Cg transform='translate(175,160) scale(0.55)'%3E%3Cpath d='M25,15 Q40,2 55,15 Q75,8 85,22 Q105,25 98,42 Q108,65 102,82 Q55,88 12,82 Q5,65 15,42 Q5,25 25,15Z' fill='%23B892D6' opacity='.85'/%3E%3Ccircle cx='42' cy='36' r='2.3' fill='%23222'/%3E%3Ccircle cx='68' cy='38' r='2.3' fill='%23222'/%3E%3Cpath d='M36,46 Q55,53 74,47' stroke='%23222' stroke-width='2' fill='none' stroke-linecap='round'/%3E%3C/g%3E%3C/svg%3E");animation:tw 5s ease-in-out infinite}}
</style>''', unsafe_allow_html=True)

st.markdown("### 👘 유카타 색상 비교 (2021년 vs 2025년)")
d1 = pd.DataFrame({"항목":["남색","검정","보라","핑크","하늘","파랑","빨강","흰색","초록"],"20대":[8,5,3,8,7,4,5,2,1],"30대":[12,7,6,6,5,5,4,2,2],"40대":[10,6,6,4,4,4,3,2,2],"50대":[7,4,4,2,2,2,2,1,1],"60대":[4,2,3,1,1,1,1,0,1]})
d3 = pd.DataFrame({"항목":["남색","검정","파랑","하늘","보라","흰색","초록","핑크","빨강"],"20대":[14,7,6,7,3,5,2,4,2],"30대":[18,8,7,6,5,4,3,2,1],"40대":[16,6,6,4,5,3,2,1,1],"50대":[11,4,4,2,3,1,1,0,0],"60대":[7,2,2,1,2,1,1,0,0]})
cs = ["20대","30대","40대","50대","60대"]
s = st.sidebar.multiselect("연령대 선택", cs, default=cs)

def chart(df, tit, cols):
    t = df.copy()
    t["합계"] = t[cols].sum(axis=1)
    t = t.sort_values("합계", ascending=False)
    ml = t.melt(["항목","합계"], cols, "연령대", "수치")
    mx = max(ml["수치"].max(), 1)
    b = alt.Chart(ml).encode(x=alt.X("수치:Q", scale=alt.Scale(domain=[0, mx])), y=alt.Y("항목:N", sort=t["항목"].tolist(), title=None), yOffset=alt.YOffset("연령대:N", sort=cols))
    tp = b.mark_bar(size=10, opacity=0.8, stroke="#fff", strokeDash=[3,2]).encode(color=alt.Color("연령대:N", scale=alt.Scale(domain=cols, range=["#FF9AA2","#FFDAC1","#B5EAD7","#C7CEEA","#E2F0CB"][:len(cols)])))
    return tp.properties(title=tit, height=480, background="transparent").interactive(), t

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

components.html("""<script>
const p = window.parent.document;
if (!p.getElementById('mz')) {
  const o = p.createElement('div');
  o.id = 'mz';
  o.style.cssText = 'position:fixed;inset:0;z-index:999999;background:rgba(255,240,245,.96);display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:sans-serif';
  o.innerHTML = `<h2 style="color:#FF5D8F;margin:0 0 8px">👘 미로를 통과해 데이터 창으로 들어가자!</h2><p id="msg" style="color:#555;margin:0 0 12px;font-weight:bold">START에 마우스를 올린 뒤 분홍 길을 따라 GOAL까지 이동하세요!</p><canvas id="cv" width="420" height="300" style="border:4px solid #FF5D8F;border-radius:16px;background:#FFF;cursor:crosshair"></canvas>`;
  p.body.appendChild(o);
  const c = o.querySelector('#cv'), x = c.getContext('2d'), m = o.querySelector('#msg');
  let on = false;
  function draw() {
    x.fillStyle = '#FFE5EC'; x.fillRect(0, 0, 420, 300);
    x.fillStyle = '#FFF';
    x.fillRect(20, 30, 140, 44); x.fillRect(116, 30, 44, 150); x.fillRect(116, 136, 180, 44); x.fillRect(252, 136, 44, 114); x.fillRect(252, 206, 148, 44);
    x.fillStyle = '#FF5D8F'; x.fillRect(20, 30, 52, 44);
    x.fillStyle = '#06D6A0'; x.fillRect(348, 206, 52, 44);
    x.fillStyle = '#FFF'; x.font = 'bold 12px sans-serif';
    x.fillText('START', 26, 56); x.fillText('GOAL', 357, 232);
  }
  draw();
  c.onmousemove = e => {
    const r = c.getBoundingClientRect(), px = e.clientX - r.left, py = e.clientY - r.top;
    if (px >= 20 && px <= 72 && py >= 30 && py <= 74) { on = true; m.innerText = '좋아요! 벽(분홍색)에 닿지 않게 GOAL까지 이동하세요!'; }
    if (on) {
      const d = x.getImageData(px, py, 1, 1).data;
      if (d[0] === 255 && d[1] === 229 && d[2] === 236) { on = false; m.innerText = '앗, 벽에 닿았어요! START부터 다시 시작하세요!'; draw(); }
      else {
        x.fillStyle = '#FF85A1'; x.beginPath(); x.arc(px, py, 3, 0, 7); x.fill();
        if (px >= 348 && px <= 400 && py >= 206 && py <= 250) { m.innerText = '성공! 데이터 창으로 입장합니다...'; setTimeout(() => o.remove(), 400); }
      }
    }
  };
}
</script>""", height=0)

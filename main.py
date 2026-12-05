import streamlit as st
import pandas as pd
import altair as alt
import streamlit.components.v1 as components

st.set_page_config(layout="wide")

lady = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 220'%3E%3Ccircle cx='60' cy='38' r='22' fill='%233B2820'/%3E%3Ccircle cx='60' cy='20' r='10' fill='%233B2820'/%3E%3Ccircle cx='70' cy='22' r='4' fill='%23FF5D8F'/%3E%3Ccircle cx='60' cy='42' r='16' fill='%23FFE5D9'/%3E%3Ccircle cx='54' cy='41' r='2' fill='%23222'/%3E%3Ccircle cx='66' cy='41' r='2' fill='%23222'/%3E%3Cpath d='M56,48 Q60,52 64,48' stroke='%23E63946' stroke-width='1.5' fill='none'/%3E%3Cpath d='M36,64 L84,64 L92,195 L28,195 Z' fill='%23FFC2D1'/%3E%3Cpath d='M48,64 L60,82 L72,64' fill='none' stroke='%23FFF' stroke-width='4'/%3E%3Cpath d='M22,66 L38,66 L38,125 L22,125 Z' fill='%23FFB3C6'/%3E%3Cpath d='M82,66 L98,66 L98,125 L82,125 Z' fill='%23FFB3C6'/%3E%3Crect x='34' y='96' width='52' height='22' rx='3' fill='%23E63946'/%3E%3Cpath d='M52,107 L68,107' stroke='%23FFD166' stroke-width='3'/%3E%3Ccircle cx='45' cy='150' r='5' fill='%23FF5D8F' opacity='.7'/%3E%3Ccircle cx='72' cy='170' r='6' fill='%23FF5D8F' opacity='.7'/%3E%3Cellipse cx='48' cy='202' rx='8' ry='4' fill='%23333'/%3E%3Cellipse cx='72' cy='202' rx='8' ry='4' fill='%23333'/%3E%3C/svg%3E"
intro = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 380 230'%3E%3Cg transform='translate(5,10)'%3E%3Ccircle cx='60' cy='38' r='22' fill='%233B2820'/%3E%3Ccircle cx='60' cy='20' r='10' fill='%233B2820'/%3E%3Ccircle cx='70' cy='22' r='4' fill='%23FF5D8F'/%3E%3Ccircle cx='60' cy='42' r='16' fill='%23FFE5D9'/%3E%3Ccircle cx='54' cy='41' r='2' fill='%23222'/%3E%3Ccircle cx='66' cy='41' r='2' fill='%23222'/%3E%3Cpath d='M56,48 Q60,52 64,48' stroke='%23E63946' stroke-width='1.5' fill='none'/%3E%3Cpath d='M36,64 L84,64 L92,195 L28,195 Z' fill='%23FFC2D1'/%3E%3Cpath d='M48,64 L60,82 L72,64' fill='none' stroke='%23FFF' stroke-width='4'/%3E%3Cpath d='M22,66 L38,66 L38,125 L22,125 Z' fill='%23FFB3C6'/%3E%3Cpath d='M82,66 L98,66 L98,125 L82,125 Z' fill='%23FFB3C6'/%3E%3Crect x='34' y='96' width='52' height='22' rx='3' fill='%23E63946'/%3E%3Cpath d='M52,107 L68,107' stroke='%23FFD166' stroke-width='3'/%3E%3Cellipse cx='48' cy='202' rx='8' ry='4' fill='%23333'/%3E%3Cellipse cx='72' cy='202' rx='8' ry='4' fill='%23333'/%3E%3C/g%3E%3Cg transform='translate(115,18)'%3E%3Cpath d='M25,10 H245 Q260,10 260,25 V65 Q260,80 245,80 H45 L15,92 L25,72 V25 Q25,10 40,10 Z' fill='%23FFF' stroke='%23FF5D8F' stroke-width='3.5'/%3E%3Ctext x='142' y='52' text-anchor='middle' font-size='21' font-weight='800' fill='%23FF5D8F' font-family='sans-serif'%3E데이터 비교해볼까?%3C/text%3E%3C/g%3E%3C/svg%3E"
bell = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='150'%3E%3Cg transform='translate(20,0)'%3E%3Cline x1='30' y1='0' x2='30' y2='18' stroke='%23E63946' stroke-width='1.5'/%3E%3Cpath d='M12,42 Q12,18 30,18 Q48,18 48,42 Q48,54 42,58 L18,58 Q12,54 12,42 Z' fill='%23FF4D6D' fill-opacity='.65' stroke='%23D90429' stroke-width='1.5'/%3E%3Ccircle cx='30' cy='38' r='6' fill='%23FFF' opacity='.85'/%3E%3Ccircle cx='30' cy='38' r='2.5' fill='%23E63946'/%3E%3Cline x1='30' y1='58' x2='30' y2='74' stroke='%23D90429' stroke-width='1.2'/%3E%3Ccircle cx='30' cy='66' r='2.5' fill='%23FF758F'/%3E%3Crect x='22' y='74' width='16' height='46' rx='1' fill='%23E63946' opacity='.9'/%3E%3C/g%3E%3Cg transform='translate(125,0) scale(0.82)'%3E%3Cline x1='30' y1='0' x2='30' y2='18' stroke='%23E63946' stroke-width='1.5'/%3E%3Cpath d='M12,42 Q12,18 30,18 Q48,18 48,42 Q48,54 42,58 L18,58 Q12,54 12,42 Z' fill='%23FF4D6D' fill-opacity='.65' stroke='%23D90429' stroke-width='1.5'/%3E%3Ccircle cx='30' cy='38' r='6' fill='%23FFF' opacity='.85'/%3E%3Ccircle cx='30' cy='38' r='2.5' fill='%23E63946'/%3E%3Cline x1='30' y1='58' x2='30' y2='74' stroke='%23D90429' stroke-width='1.2'/%3E%3Crect x='22' y='74' width='16' height='46' rx='1' fill='%23E63946' opacity='.9'/%3E%3C/g%3E%3C/svg%3E"
bg = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='360' height='360'%3E%3Ctext x='20' y='45' font-size='22'%3E👘%3C/text%3E%3Ctext x='185' y='35' fill='%23FFD166' font-size='14'%3E✦%3C/text%3E%3Ctext x='290' y='85' font-size='24'%3E👘%3C/text%3E%3Ctext x='95' y='145' fill='%23FF85A1' font-size='15'%3E✧%3C/text%3E%3Ctext x='45' y='265' font-size='22'%3E👘%3C/text%3E%3Ctext x='305' y='275' font-size='19'%3E👘%3C/text%3E%3Cg transform='translate(175,160) scale(0.55)'%3E%3Cpath d='M25,15 Q40,2 55,15 Q75,8 85,22 Q105,25 98,42 Q108,65 102,82 Q55,88 12,82 Q5,65 15,42 Q5,25 25,15Z' fill='%23B892D6' opacity='.85'/%3E%3Ccircle cx='42' cy='36' r='2.3' fill='%23222'/%3E%3Ccircle cx='68' cy='38' r='2.3' fill='%23222'/%3E%3Cpath d='M36,46 Q55,53 74,47' stroke='%23222' stroke-width='2' fill='none' stroke-linecap='round'/%3E%3C/g%3E%3C/svg%3E"

st.markdown(f'''<style>
@keyframes tw{{0%,100%{{background-position:0 0;opacity:.7}}50%{{background-position:45px 60px;opacity:1}}}}
@keyframes sway{{0%,100%{{transform:rotate(-3.5deg)}}50%{{transform:rotate(3.5deg)}}}}
@keyframes fadeOut{{0%,88%{{opacity:1;visibility:visible}}100%{{opacity:0;visibility:hidden}}}}
@keyframes spin{{0%{{transform:rotate(0deg)}}100%{{transform:rotate(360deg)}}}}
@keyframes bar{{0%{{width:0%}}100%{{width:100%}}}}
@keyframes walk{{0%{{right:-180px;opacity:0}}8%,92%{{opacity:.85}}100%{{right:105%;opacity:0}}}}
#ld{{position:fixed;inset:0;z-index:999999;background:radial-gradient(circle,#FFF 35%,#FFC2D1 100%);display:flex;flex-direction:column;align-items:center;justify-content:center;animation:fadeOut 5s ease-in-out forwards;pointer-events:none}}
.sp{{width:64px;height:64px;border:6px solid #FFE5EC;border-top-color:#FF5D8F;border-radius:50%;animation:spin 1s linear infinite;margin-bottom:18px}}
.pb{{width:260px;height:12px;background:#FFE5EC;border-radius:99px;overflow:hidden;margin-top:14px}}
.pf{{height:100%;background:linear-gradient(90deg,#FF85A1,#E63946);animation:bar 4.6s ease-out forwards}}
[data-testid="stMain"]::before{{content:"";position:fixed;top:-5px;left:-2%;width:104%;height:150px;pointer-events:none;z-index:2;background:url("{bell}") repeat-x top left;transform-origin:top center;animation:sway 3.2s ease-in-out infinite}}
[data-testid="stMain"]::after{{content:"";position:fixed;bottom:15px;right:-180px;width:150px;height:270px;pointer-events:none;z-index:1;background:url("{lady}") no-repeat center/contain;animation:walk 14s linear infinite}}
[data-testid="stAppViewContainer"]{{background:radial-gradient(circle,#FFF 50%,#FF85A1 100%)!important}}
[data-testid="stMain"]>div:first-child{{position:relative;max-width:100%!important;padding:4.5rem 3rem 5rem!important;min-height:100vh!important}}
[data-testid="stMain"]>div:first-child::before{{content:"";position:absolute;inset:0;pointer-events:none;background:url("{bg}");animation:tw 5s ease-in-out infinite}}
</style>
<div id="ld"><div class="sp"></div><div style="font-size:1.6rem;font-weight:800;color:#FF5D8F">👘 유카타 데이터 불러오는 중...</div><div class="pb"><div class="pf"></div></div></div>''', unsafe_allow_html=True)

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
if (!p.getElementById('tt')) {
  const o = p.createElement('div');
  o.id = 'tt';
  o.style.cssText = 'position:fixed;inset:0;z-index:999998;background:rgba(255,240,245,.96);display:none;flex-direction:column;align-items:center;justify-content:center;font-family:sans-serif';
  o.innerHTML = `<h2 style="color:#FF5D8F;margin:0 0 6px">👘 유카타 테트리스</h2>
  <p style="color:#555;margin:0 0 10px;font-size:14px">← → 이동 | ↑ 회전 | ↓ 내리기 · 점수: <b id="sc" style="color:#E63946">0</b></p>
  <canvas id="cv" width="240" height="400" style="border:4px solid #FF5D8F;border-radius:14px;background:#FFF"></canvas>
  <button id="go" style="margin-top:12px;padding:9px 22px;border:none;border-radius:99px;background:#FF5D8F;color:#FFF;font-weight:800;font-size:15px;cursor:pointer">데이터 창 바로 보기 👘</button>`;
  p.body.appendChild(o);
  const c = o.querySelector('#cv'), x = c.getContext('2d'), sc = o.querySelector('#sc');
  const W = 10, H = 16, S = 24, cols = ['#2B2D42','#7209B7','#FF5D8F','#4CC9F0','#4361EE','#E63946','#2A9D8F'];
  const shp = [[[1,1,1,1]],[[1,1],[1,1]],[[0,1,0],[1,1,1]],[[1,0,0],[1,1,1]],[[0,0,1],[1,1,1]],[[1,1,0],[0,1,1]],[[0,1,1],[1,1,0]]];
  let bd = Array.from({length:H},()=>Array(W).fill(0)), cur, pts = 0, run = false;
  function tile(gx, gy, v) {
    const px = gx*S, py = gy*S, cl = cols[v-1], fem = v%2===1;
    x.fillStyle = '#FFF0F5'; x.fillRect(px+1, py+1, S-2, S-2);
    x.fillStyle = '#3B2820'; x.beginPath(); x.arc(px+12, py+6, 4.5, 0, 7); x.fill();
    if (fem) { x.beginPath(); x.arc(px+12, py+2, 2.5, 0, 7); x.fill(); x.fillStyle='#FF5D8F'; x.fillRect(px+14,py+2,2,2); }
    x.fillStyle = '#FFE5D9'; x.beginPath(); x.arc(px+12, py+7, 3.3, 0, 7); x.fill();
    x.fillStyle = cl; x.beginPath(); x.moveTo(px+6,py+11); x.lineTo(px+18,py+11); x.lineTo(px+20,py+22); x.lineTo(px+4,py+22); x.fill();
    x.strokeStyle = '#FFF'; x.lineWidth = 1.2; x.beginPath(); x.moveTo(px+9,py+11); x.lineTo(px+12,py+15); x.lineTo(px+15,py+11); x.stroke();
    x.fillStyle = '#FFD166'; x.fillRect(px+6, py+15, 12, 2.5);
  }
  function spawn() {
    const i = Math.floor(Math.random()*shp.length);
    cur = {m:shp[i], x:3, y:0, v:i+1};
    if (hit(cur.m, cur.x, cur.y)) { run = false; setTimeout(()=>o.remove(), 600); }
  }
  function hit(m, ox, oy) {
    return m.some((r,dy)=>r.some((v,dx)=>v && (ox+dx<0 || ox+dx>=W || oy+dy>=H || (oy+dy>=0 && bd[oy+dy][ox+dx]))));
  }
  function draw() {
    x.clearRect(0, 0, 240, 400);
    bd.forEach((r,y)=>r.forEach((v,cx)=>v && tile(cx,y,v)));
    if (cur) cur.m.forEach((r,dy)=>r.forEach((v,dx)=>v && tile(cur.x+dx, cur.y+dy, cur.v)));
  }
  function drop() {
    if (!run) return;
    if (!hit(cur.m, cur.x, cur.y+1)) cur.y++;
    else {
      cur.m.forEach((r,dy)=>r.forEach((v,dx)=>{ if(v && cur.y+dy>=0) bd[cur.y+dy][cur.x+dx]=cur.v; }));
      bd = bd.filter(r=>r.some(v=>!v));
      const cln = H - bd.length;
      if (cln) { pts += cln*100; sc.innerText = pts; while(bd.length<H) bd.unshift(Array(W).fill(0)); }
      spawn();
    }
    draw();
  }
  window.parent.addEventListener('keydown', e => {
    if (!run) return;
    if (e.key==='ArrowLeft' && !hit(cur.m, cur.x-1, cur.y)) cur.x--;
    else if (e.key==='ArrowRight' && !hit(cur.m, cur.x+1, cur.y)) cur.x++;
    else if (e.key==='ArrowDown') drop();
    else if (e.key==='ArrowUp') {
      const rot = cur.m[0].map((_,i)=>cur.m.map(r=>r[i]).reverse());
      if (!hit(rot, cur.x, cur.y)) cur.m = rot;
    }
    if (['ArrowLeft','ArrowRight','ArrowUp','ArrowDown'].includes(e.key)) { e.preventDefault(); draw(); }
  });
  o.querySelector('#go').onclick = () => { run = false; o.remove(); };
  setTimeout(() => { o.style.display = 'flex'; run = true; spawn(); draw(); setInterval(drop, 550); }, 5000);
}
</script>""", height=0)

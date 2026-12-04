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
  o.innerHTML = `<h2 style="color:#FF5D8F;margin:0 0 8px">👘 미로를 통과해 데이터 창으로 들어가자!</h2><p id="msg" style="color:#555;margin:0 0 12px;font-weight:bold">START에 마우스를 올린 뒤 좁은 흰색 길을 따라 GOAL까지 이동하세요!</p><canvas id="cv" width="480" height="340" style="border:4px solid #FF5D8F;border-radius:16px;background:#FFF;cursor:crosshair"></canvas>`;
  p.body.appendChild(o);
  const c = o.querySelector('#cv'), x = c.getContext('2d'), m = o.querySelector('#msg');
  let on = false;
  const path = [[15,20,125,28],[112,20,28,120],[45,112,95,28],[45,112,28,110],[45,194,165,28],[182,70,28,152],[182,70,115,28],[269,70,28,185],[200,227,97,28],[200,227,28,85],[200,284,165,28],[337,140,28,172],[337,140,128,28],[112,70,50,26],[269,145,50,26],[337,225,55,26]];
  function draw() {
    x.fillStyle = '#FFE5EC'; x.fillRect(0, 0, 480, 340);
    x.fillStyle = '#FFF';
    path.forEach(r => x.fillRect(r[0], r[1], r[2], r[3]));
    x.fillStyle = '#FF5D8F'; x.fillRect(15, 20, 44, 28);
    x.fillStyle = '#06D6A0'; x.fillRect(421, 140, 44, 28);
    x.fillStyle = '#FFF'; x.font = 'bold 11px sans-serif';
    x.fillText('START', 18, 38); x.fillText('GOAL', 427, 158);
  }
  draw();
  c.onmousemove = e => {
    const r = c.getBoundingClientRect(), px = e.clientX - r.left, py = e.clientY - r.top;
    if (px >= 15 && px <= 59 && py >= 20 && py <= 48) { on = true; m.innerText = '출발! 꺾이는 길과 막다른 길에 주의하세요!'; }
    if (on) {
      const d = x.getImageData(px, py, 1, 1).data;
      if (d[0] === 255 && d[1] === 229 && d[2] === 236) { on = false; m.innerText = '앗, 벽에 닿았어요! START부터 다시 도전하세요!'; draw(); }
      else {
        x.fillStyle = '#FF85A1'; x.beginPath(); x.arc(px, py, 2.5, 0, 7); x.fill();
        if (px >= 421 && px <= 465 && py >= 140 && py <= 168) { m.innerText = '클리어! 데이터 창으로 입장합니다...'; setTimeout(() => o.remove(), 400); }
      }
    }
  };
}
</script>""", height=0)

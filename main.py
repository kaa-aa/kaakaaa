d3 = pd.DataFrame({
    "항목":["남색","검정","파랑","하늘","보라","흰색","초록","핑크","빨강"],
    "20대":[14,7,6,7,3,5,2,4,2],
    "30대":[18,8,7,6,5,4,3,2,1],
    "40대":[16,6,6,4,5,3,2,1,1],
    "50대":[11,4,4,2,3,1,1,0,0],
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
    b = alt.Chart(ml).encode(
        x=alt.X("수치:Q", scale=alt.Scale(domain=[0, mx])),
        y=alt.Y("항목:N", sort=t["항목"].tolist(), title=None),
        yOffset=alt.YOffset("연령대:N", sort=cols)
    )
    rng = ["#FF9AA2","#FFDAC1","#B5EAD7","#C7CEEA","#E2F0CB"][:len(cols)]
    tp = b.mark_bar(
        size=10, opacity=0.8, stroke="#fff", strokeDash=[3,2]
    ).encode(color=alt.Color("연령대:N", scale=alt.Scale(domain=cols, range=rng)))
    return tp.properties(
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

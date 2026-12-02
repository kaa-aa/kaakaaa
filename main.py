import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(layout="wide")
st.markdown('''<style>
.stApp{background:radial-gradient(circle at center,#FFFFFF 50%,#FF85A1 100%)!important}
.stApp::before{content:"";position:fixed;inset:0;pointer-events:none;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='400' height='400'%3E%3Ctext x='25' y='45' fill='%23FF85A1' font-size='14'%3E✦%3C/text%3E%3Ctext x='185' y='30' fill='%23FFD166' font-size='10'%3E★%3C/text%3E%3Ctext x='330' y='75' fill='%23FFFFFF' font-size='16'%3E✧%3C/text%3E%3Ctext x='95' y='140' fill='%23FFD166' font-size='13'%3E✦%3C/text%3E%3Ctext x='260' y='165' fill='%23FF85A1' font-size='9'%3E★%3C/text%3E%3Ctext x='40' y='245' fill='%23FFFFFF' font-size='15'%3E✦%3C/text%3E%3Ctext x='150' y='280' fill='%23FF85A1' font-size='11'%3E✧%3C/text%3E%3Ctext x='355' y='230' fill='%23FFD166' font-size='15'%3E★%3C/text%3E%3Ctext x='215' y='360' fill='%23FFFFFF' font-size='12'%3E✦%3C/text%3E%3Ctext x='75' y='375' fill='%23FFD166' font-size='10'%3E✧%3C/text%3E%3Ctext x='310' y='340' fill='%23FF85A1' font-size='14'%3E★%3C/text%3E%3C/svg%3E");opacity:.85}
.block-container{max-width:1600px;padding-top:2rem}
</style>''', unsafe_allow_html=True)

st.markdown("### 👘 유카타 색상 비교 (2021년 vs 2025년)")

e = {"20대":"🐰","30대":"🐱","40대":"🐻","50대":"🦊","60대":"🐼"}
d1 = pd.DataFrame({"항목":["남색","검정","보라","핑크","하늘","파랑","빨강","흰색","초록"],"20대":[8,5,3,8,7,4,5,2,1],"30대":[12,7,6,6,5,5,4,2,2],"40대":[10,6,6,4,4,4,3,2,2],"50대":[7,4,4,2,2,2,2,1,1],"60대":[4,2,3,1,1,1,1,0,1]})
d3 = pd.DataFrame({"항목":["남색","검정","파랑","하늘","보라","흰색","초록","핑크","빨강"],"20대":[14,7,6,7,3,5,2,4,2],"30대":[18,8,7,6,5,4,3,2,1],"40대":[16,6,6,4,5,3,2,1,1],"50대":[11,4,4,2,3,1,1,0,0],"60대":[7,2,2,1,2,1,1,0,0]})

s = st.sidebar.multiselect("연령대 선택", ["20대","30대","40대","50대","60대"], default=["20대","30대","40대","50대","60대"])

def make_chart(df, title, cols):
    t = df.copy()
    t["합계"] = t[cols].sum(axis=1)
    t = t.sort_values("합계", ascending=False)
    ml = t.melt(["항목","합계"], cols, "연령대", "수치")
    mx = max(ml["수치"].max(), 1)
    ml["띠"] = ml.apply(lambda r: e[r["연령대"]] * int(round(r["수치"] * (35 / mx))), axis=1)
    b = alt.Chart(ml).encode(x=alt.X("수치:Q", scale=alt.Scale(domain=[0, mx]), title="수치"), y=alt.Y("항목:N", sort=t["항목"].tolist(), title=None), yOffset=alt.YOffset("연령대:N", sort=cols))
    tp = b.mark_bar(size=10, opacity=0.65, stroke="#fff", strokeDash=[3,2]).encode(color=alt.Color("연령대:N", scale=alt.Scale(domain=cols, range=["#FF9AA2","#FFDAC1","#B5EAD7","#C7CEEA","#E2F0CB"][:len(cols)]), legend=alt.Legend(title="연령대")))
    tx = b.mark_text(align="right", dx=-2, size=9, baseline="middle").encode(x="수치:Q", text="띠:N")
    return (tp + tx).properties(title=title, height=480, background="transparent").interactive(), t

if s:
    chart1, table1 = make_chart(d1, "2021년 색상", s)
    chart2, table2 = make_chart(d3, "2025년 색상", s)
    col1, col2 = st.columns(2)
    with col1: st.altair_chart(chart1, use_container_width=True)
    with col2: st.altair_chart(chart2, use_container_width=True)
    st.divider()
    st.markdown("### 📊 연도별 색상 데이터 비교")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### 2021년 데이터")
        st.dataframe(table1[["항목","합계"] + s], hide_index=True, use_container_width=True)
    with col2:
        st.markdown("#### 2025년 데이터")
        st.dataframe(table2[["항목","합계"] + s], hide_index=True, use_container_width

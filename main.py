import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(layout="wide")
st.markdown("### 👘 유카타 분석 (1929~1930 & 2021·2025)")

d1 = pd.DataFrame({"항목":["남색","검정","보라","핑크","하늘","파랑","빨강","흰색","초록"],"20대":[8,5,3,8,7,4,5,2,1],"30대":[12,7,6,6,5,5,4,2,2],"40대":[10,6,6,4,4,4,3,2,2],"50대":[7,4,4,2,2,2,2,1,1],"60대":[4,2,3,1,1,1,1,0,1]})
d2 = pd.DataFrame({"항목":["무지","벚꽃","동백","모란","나비","창포","봉황","송죽매","부채"],"20대":[9,8,7,6,4,1,1,1,1],"30대":[10,8,6,6,4,2,2,2,2],"40대":[7,6,5,5,2,3,2,2,2],"50대":[4,4,3,3,1,2,2,2,2],"60대":[2,2,2,2,1,1,1,1,1]})
d3 = pd.DataFrame({"항목":["남색","검정","파랑","하늘","보라","흰색","초록","핑크","빨강"],"20대":[14,7,6,7,3,5,2,4,2],"30대":[18,8,7,6,5,4,3,2,1],"40대":[16,6,6,4,5,3,2,1,1],"50대":[11,4,4,2,3,1,1,0,0],"60대":[7,2,2,1,2,1,1,0,0]})
d4 = pd.DataFrame({"항목":["모던도안","화초무늬","기하학풍","쪽빛바탕","백청대비"],"1929년":[45,40,35,50,45],"1930년":[55,45,45,45,50]})

emo = {"20대":"🐰","30대":"🐱","40대":"🐻","50대":"🦊","60대":"🐼","1929년":"🏮","1930년":"🎐"}
m = st.sidebar.radio("선택", ["2021년", "2025년", "1929~1930년"])

def plot(df, title, cols, g="연령대"):
    t = df.copy()
    t["합계"] = t[cols].sum(axis=1)
    t = t.sort_values("합계", ascending=False)
    ml = t.melt(["항목", "합계"], cols, g, "수치")
    rows = [{"항목":r["항목"],g:r[g],"x":i-0.5,"동물":emo[r[g]]} for _,r in ml.iterrows() for i in range(1,int(r["수치"])+1)]
    c1, c2 = st.columns([3, 2])
    with c1:
        tp = alt.Chart(ml).mark_bar(size=14, opacity=0.72, stroke="#fff", strokeDash=[3,2]).encode(
            x="수치:Q", y=alt.Y("항목:N", sort=t["항목"].tolist(), scale=alt.Scale(paddingInner=0.35)),
            yOffset=alt.YOffset(f"{g}:N", sort=cols),
            color=alt.Color(f"{g}:N", scale=alt.Scale(range=["#FF9AA2","#FFDAC1","#B5EAD7","#C7CEEA","#E2F0CB"]))
        )
        ic = alt.Chart(pd.DataFrame(rows)).mark_text(size=11, baseline="middle").encode(
            x="x:Q", y=alt.Y("항목:N", sort=t["항목"].tolist(), scale=alt.Scale(paddingInner=0.35)),
            yOffset=alt.YOffset(f"{g}:N", sort=cols), text="동물:N"
        )
        st.altair_chart((tp + ic).properties(title=title, height=860).interactive(), use_container_width=True)
    with c2: st.dataframe(t[["항목", "합계"] + cols], hide_index=True, height=780)
    st.divider()

if "1929" in m:
    s = st.sidebar.multiselect("연도", ["1929년", "1930년"], default=["1929년", "1930년"])
    if s: plot(d4, "1929~1930년 무늬·색상", s, "연도")
else:
    s = st.sidebar.multiselect("연령대", ["20대", "30대", "40대", "50대", "60대"], default=["20대", "30대", "40대", "50대", "60대"])
    if s:
        if "2021" in m: plot(d1, "2021년 색상", s); plot(d2, "2021년 무늬", s)
        else: plot(d3, "2025년 색상", s)

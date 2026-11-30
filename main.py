import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(layout="wide")
st.title("👘 유카타 트렌드 분석 (1929~1930년 & 2021·2025년)")

d1 = pd.DataFrame({
    "항목": ["남색", "검정", "보라", "핑크", "하늘색", "파랑", "빨강", "흰색", "초록"],
    "20대": [8, 5, 3, 8, 7, 4, 5, 2, 1],
    "30대": [12, 7, 6, 6, 5, 5, 4, 2, 2],
    "40대": [10, 6, 6, 4, 4, 4, 3, 2, 2],
    "50대": [7, 4, 4, 2, 2, 2, 2, 1, 1],
    "60대": [4, 2, 3, 1, 1, 1, 1, 0, 1]
})

d2 = pd.DataFrame({
    "항목": ["무지", "벚꽃", "동백", "모란", "나비", "창포", "봉황", "송죽매", "부채"],
    "20대": [9, 8, 7, 6, 4, 1, 1, 1, 1],
    "30대": [10, 8, 6, 6, 4, 2, 2, 2, 2],
    "40대": [7, 6, 5, 5, 2, 3, 2, 2, 2],
    "50대": [4, 4, 3, 3, 1, 2, 2, 2, 2],
    "60대": [2, 2, 2, 2, 1, 1, 1, 1, 1]
})

d3 = pd.DataFrame({
    "항목": ["남색", "검정", "파랑", "하늘색", "보라", "흰색", "초록", "핑크", "빨강"],
    "20대": [14, 7, 6, 7, 3, 5, 2, 4, 2],
    "30대": [18, 8, 7, 6, 5, 4, 3, 2, 1],
    "40대": [16, 6, 6, 4, 5, 3, 2, 1, 1],
    "50대": [11, 4, 4, 2, 3, 1, 1, 0, 0],
    "60대": [7, 2, 2, 1, 2, 1, 1, 0, 0]
})

d4_p = pd.DataFrame({
    "항목": ["모던·신감각 도안", "대담한 화초무늬", "기하학·아르데코풍", "전통 중형무늬", "줄무늬·격자"],
    "1929년": [45, 40, 35, 30, 25],
    "1930년": [55, 45, 45, 25, 30]
})

d4_c = pd.DataFrame({
    "항목": ["쪽빛·남색 바탕", "흰 바탕에 청색", "검정·짙은 감색", "선명한 파스텔", "보라·자주계열"],
    "1929년": [50, 45, 30, 25, 20],
    "1930년": [45, 50, 35, 40, 25]
})

m = st.sidebar.radio("연도 선택", ["2021년 데이터", "2025년 데이터", "1929~1930년 데이터"])

def plot(df, title, cols, g="연령대"):
    t = df.copy()
    t["합계"] = t[cols].sum(axis=1)
    t = t.sort_values("합계", ascending=False)
    order = t["항목"].tolist()
    ml = t.melt(["항목", "합계"], cols, g, "수치")

    base = alt.Chart(ml).encode(
        x=alt.X("수치:Q", title="득표수 / 지수", scale=alt.Scale(padding=15)),
        y=alt.Y(
            "항목:N",
            sort=order,
            title=None,
            axis=alt.Axis(labelFontSize=13, labelFontWeight="bold", grid=True, gridDash=[2, 2])
        ),
        yOffset=alt.YOffset(f"{g}:N", sort=cols)
    )

    bars = base.mark_bar(cornerRadiusEnd=3, height=13).encode(
        color=alt.Color(
            f"{g}:N",
            sort=cols,
            title=g,
            scale=alt.Scale(scheme="tableau10"),
            legend=alt.Legend(orient="top", titleFontSize=12, labelFontSize=12)
        ),
        tooltip=["항목", g, "수치", "합계"]
    )

    text = base.mark_text(align="left", baseline="middle", dx=4, fontSize=11).encode(
        text=alt.Text("수치:Q")
    )

    chart = (bars + text).properties(
        title=alt.TitleParams(title, fontSize=16, anchor="start"),
        height=alt.Step(max(16 * len(cols) + 18, 55))
    )

    st.altair_chart(chart, use_container_width=True)
    with st.expander(f"📋 {title} 상세 표 보기"):
        st.dataframe(t[["항목", "합계"] + cols], hide_index=True, use_container_width=True)

if "1929" in m:
    s = st.sidebar.multiselect("세부 연도", ["1929년", "1930년"], default=["1929년", "1930년"])
    if s:
        c1, c2 = st.columns(2)
        with c1:
            plot(d4_p, "1929~1930년 유행 유카타 무늬", s, "연도")
        with c2:
            plot(d4_c, "1929~1930년 유행 유카타 색상", s, "연도")
else:
    ages = ["20대", "30대", "40대", "50대", "60대"]
    s = st.sidebar.multiselect("연령대", ages, default=ages)
    if s:
        if "2021" in m:
            c1, c2 = st.columns(2)
            with c1:
                plot(d1, "2021년 선호 색상", s)
            with c2:
                plot(d2, "2021년 선호 무늬", s)
        else:
            plot(d3, "2025년 유카타 색상", s)

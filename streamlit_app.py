import streamlit as st
import pandas as pd
import numpy as np

st.title("🎈 Streamlit 요소 데모 페이지")
st.write("이 페이지는 Streamlit에서 자주 사용하는 다양한 요소들을 보여줍니다.")

st.header("1. 텍스트와 마크다운")
st.subheader("- 일반 텍스트")
st.text("이것은 일반 텍스트입니다.")
st.subheader("- 마크다운")
st.markdown("**굵은 글씨**, *이탤릭*, [Streamlit Docs](https://docs.streamlit.io/)")

st.header("2. 입력 위젯")
name = st.text_input("이름을 입력하세요:")
age = st.number_input("나이", min_value=0, max_value=120, value=25)
agree = st.checkbox("동의합니다")
option = st.selectbox("좋아하는 동물은?", ["강아지", "고양이", "토끼"])
st.write(f"입력값: 이름={name}, 나이={age}, 동의={agree}, 동물={option}")

st.header("3. 버튼과 상호작용")
if st.button("클릭해보세요"):
    st.success("버튼이 눌렸습니다!")

st.header("4. 슬라이더와 날짜 선택")
value = st.slider("값을 선택하세요", 0, 100, 50)
date = st.date_input("날짜를 선택하세요")
st.write(f"슬라이더 값: {value}, 선택한 날짜: {date}")

st.header("5. 데이터프레임과 표")
df = pd.DataFrame(
    np.random.randn(5, 3),
    columns=["A", "B", "C"]
)
st.dataframe(df)
st.table(df.head(3))

st.header("6. 차트와 그래프")
st.line_chart(df)
st.bar_chart(df)

st.header("7. 파일 업로드")
uploaded_file = st.file_uploader("CSV 파일 업로드", type=["csv"])
if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
    st.write("업로드된 데이터:")
    st.dataframe(data)

st.header("8. 컬럼과 레이아웃")
col1, col2 = st.columns(2)
col1.button("왼쪽 버튼")
col2.button("오른쪽 버튼")

st.header("9. Expander(접기/펼치기)")
with st.expander("더보기"):
    st.write("이곳에 추가 정보를 넣을 수 있습니다.")

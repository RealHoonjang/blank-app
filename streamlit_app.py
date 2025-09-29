import streamlit as st
import pandas as pd
import numpy as np

st.title("🎈 Streamlit 요소 데모 페이지")
st.write("이 페이지는 Streamlit에서 자주 사용하는 다양한 요소들을 보여줍니다.")


import streamlit as st

# --- 모던 스타일 커스텀 CSS ---
st.markdown(
    """
    <style>
    .bmi-container {
        background: linear-gradient(135deg, #f8fafc 60%, #e0e7ef 100%);
        border-radius: 18px;
        box-shadow: 0 4px 24px 0 rgba(80,120,200,0.08);
        padding: 2.5rem 2rem 2rem 2rem;
        max-width: 420px;
        margin: 3rem auto 2rem auto;
    }
    .bmi-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #2d3a4a;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .bmi-desc {
        color: #5a6b7b;
        text-align: center;
        margin-bottom: 2rem;
    }
    .bmi-result {
        font-size: 1.3rem;
        font-weight: 600;
        text-align: center;
        margin: 1.5rem 0 0.5rem 0;
    }
    .bmi-recommend {
        font-size: 1.1rem;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown('<div class="bmi-container">', unsafe_allow_html=True)
st.markdown('<div class="bmi-title">💪 BMI 계산기 & 다이어트 추천</div>', unsafe_allow_html=True)
st.markdown('<div class="bmi-desc">키와 몸무게를 입력하면 BMI와 건강 메시지를 확인할 수 있습니다.</div>', unsafe_allow_html=True)

height = st.number_input("키 (cm)", min_value=100, max_value=250, value=170, step=1, key="height")
weight = st.number_input("몸무게 (kg)", min_value=30, max_value=200, value=70, step=1, key="weight")

btn = st.button("BMI 계산하기", use_container_width=True)

if btn:
    bmi = weight / ((height / 100) ** 2)
    st.markdown(f'<div class="bmi-result">당신의 BMI는 <span style="color:#3b82f6;font-weight:700">{bmi:.1f}</span> 입니다.</div>', unsafe_allow_html=True)
    if bmi < 18.5:
        st.markdown('<div class="bmi-recommend" style="color:#0ea5e9;font-weight:600">저체중입니다. 건강한 식단을 유지하세요.</div>', unsafe_allow_html=True)
    elif bmi < 23:
        st.markdown('<div class="bmi-recommend" style="color:#22c55e;font-weight:700">정상 체중입니다! 건강을 잘 유지하세요.</div>', unsafe_allow_html=True)
    elif bmi < 25:
        st.markdown('<div class="bmi-recommend" style="color:#f59e42;font-weight:700">과체중입니다. 가벼운 운동을 추천합니다.</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="bmi-recommend" style="color:#ef4444;font-weight:800">비만입니다. <span style="background:#fee2e2;padding:2px 8px;border-radius:8px;">다이어트를 강력히 추천합니다!</span></div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

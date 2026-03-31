import streamlit as st

# 1. 페이지 설정
st.set_page_config(page_title="모임 회비 관리 계산기", layout="centered")

# 2. 사진 속 "흰색 버튼"과 "슬라이더 선"을 완벽 재현하는 CSS
st.markdown("""
    <style>
    .stApp { background-color: #FFFFFF; }
    h1 { text-align: center; color: #333; font-weight: 800; }
    .stCaption { text-align: center; font-size: 1rem; color: #666; margin-bottom: 2rem; }

    /* 숫자 입력칸 스타일 (+/- 제거) */
    button[step="1"], button[step="1000"] { display: none !important; }
    div[data-baseweb="input"] { border: 1px solid #EAEAEA !important; border-radius: 4px !important; }

    /* 슬라이더: 사진처럼 얇은 선 + "하얀색" 조절 버튼 */
    .stSlider [data-baseweb="slider"] { height: 6px !important; background: #EAEAEA !important; border-radius: 3px !important; }
    .stSlider [data-baseweb="slider"] > div > div { background: #FF7F27 !important; height: 6px !important; }
    
    /* 흰색 조절 버튼(노브) 구현 - 테두리를 살짝 주어 하얀 배경에서도 보이게 설정 */
    .stSlider [role="slider"] { 
        background: #FFFFFF !important; 
        width: 18px !important; 
        height: 18px !important; 
        border: 1px solid #DDDDDD !important; 
        top: -6px !important; 
        box-shadow: 0 1px 3px rgba(0,0,0,0.1) !important;
    }
    /* 클릭 시 생기는 주황색 그림자/박스 제거 */
    .stSlider [role="slider"]:focus, .stSlider [role="slider"]:active {
        box-shadow: 0 0 0 2px rgba(255, 127, 39, 0.2) !important;
        outline: none !important;
    }

    /* 팁 숫자 칸과 되돌리기 버튼(↺) 밀착 */
    div[data-testid="column"] .stButton button {
        padding: 0px !important;
        width: 35px !important;
        height: 35px !important;
        background-color: transparent !important;
        border: 1px solid #EAEAEA !important;
        color: #666 !important;
    }

    /* 하단 Submit/Clear 버튼 */
    .stButton > button { height: 3.5rem !important; border-radius: 8px !important; font-weight: bold !important; border: none !important; }
    div[data-testid="column"]:nth-child(1) button { background-color: #ECECF1 !important; color: #333; }
    div[data-testid="column"]:nth-child(2) button { background-color: #FF7F27 !important; color: white !important; }

    /* 결과창 흰색 유지 */
    div[data-testid="stTextInput"] input:disabled {
        background-color: #FFFFFF !important;
        border: 1px solid #EAEAEA !important;
        color: #333333 !important;
        opacity: 1 !important;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. UI 구성
st.title("모임 회비 관리 계산기")
st.caption("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")

c1, c2 = st.columns(2)

with c1:
    total = st.number_input("총 금액 (원)", value=100000)
    people = st.number_input("인원 수 (명)", value=4)
    
    # 팁 비율 레이아웃
    t_left, t_right = st.columns([1.5, 1])
    with t_left:
        st.write("팁/서비스 비율 (%)")
    
    if 'tip' not in st.session_state: st.session_state.tip = 10
    
    with t_right:
        ts1, ts2 = st.columns([1.5, 1])
        with ts1:
            tip_n = st.number_input("n", value=st.session_state.tip, label_visibility="collapsed")
        with ts2:
            if st.button("↺"):
                st.session_state.tip = 10
                st.rerun()

    # 슬라이더 (이제 하얀 버튼이 보입니다)
    final_tip = st.slider("s", 0, 20, tip_n, label_visibility="collapsed")
    st.markdown("<div style='display:flex; justify-content:space-between; color:#CCC; font-size:12px; margin-top:-10px;'><span>0</span><span>20</span></div>", unsafe_allow_html=True)

# 계산
res_t = int(total * (1 + final_tip / 100))
res_p = int(res_t / people)

with c2:
    st.text_input("1인당 금액 (원)", value=f"{res_p:,}", disabled=True)
    st.text_input("팁 포함 총 금액 (원)", value=f"{res_t:,}", disabled=True)

st.write("")

# 하단 버튼
b1, b2 = st.columns(2)
with b1:
    if st.button("Clear"):
        st.session_state.tip = 10
        st.rerun()
with b2:
    st.button("Submit")
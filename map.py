import streamlit as st

# 1. 페이지 설정
st.set_page_config(page_title="고양시 테니스장 예약 도우미", page_icon="🎾")

# 2. 제목과 소개
st.title("🎾 고양시 테니스장 예약 안내소")
st.subheader("원하시는 코트를 선택하면 예약 페이지로 연결해 드립니다.")

# 3. 테니스장 정보 데이터
tennis_courts = {
    "성라 테니스장 (덕양구)": "https://www.gytennis.or.kr/views/299",
    "대화 테니스장 (일산서구)": "https://www.gytennis.or.kr/views/300",
    "중산 테니스장 (일산동구)": "https://www.gytennis.or.kr/views/301",
    "토당 테니스장 (덕양구)": "https://www.gytennis.or.kr/views/302",
    "화정 테니스장 (덕양구)": "https://www.gytennis.or.kr/views/303",
    "고양체육관 테니스장": "https://yeyak.gys.or.kr/"
}

# 4. 조회 레이아웃 구성
st.info("💡 고양시 테니스협회 예약은 회원가입 후 로그인이 필요합니다.")

# 구역 나누기
col1, col2 = st.columns(2)

# 리스트를 반으로 나눠서 출력
court_names = list(tennis_courts.keys())

with col1:
    for name in court_names[:3]:
        if st.button(name, use_container_width=True):
            st.success(f"{name} 예약 페이지로 이동합니다.")
            st.markdown(f"[클릭하여 이동하기]({tennis_courts[name]})")

with col2:
    for name in court_names[3:]:
        if st.button(name, use_container_width=True):
            st.success(f"{name} 예약 페이지로 이동합니다.")
            st.markdown(f"[클릭하여 이동하기]({tennis_courts[name]})")

# 5. 이용 꿀팁 (추가 정보)
with st.expander("📌 예약 꿀팁 보기"):
    st.write("""
    - **예약 오픈:** 보통 전월 특정 일자에 오픈되니 공지사항을 꼭 확인하세요.
    - **준비물:** 고양시민 인증이 필요한 경우가 많습니다.
    - **주의사항:** 양도 및 대리 예약은 적발 시 이용이 제한될 수 있습니다.
    """)
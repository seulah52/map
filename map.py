import streamlit as st
import pandas as pd

# 1. 페이지 설정
st.set_page_config(page_title="고양시 테니스장 예약 도우미", page_icon="🎾", layout="centered")

# 2. 제목
st.title("🎾 고양시 테니스장 통합 예약 도우미")
st.markdown("고양시 테니스장 정보를 한눈에 확인하고 예약하세요.")
st.markdown("---")

# 3. 예약 가이드 영상 (사용자 요청 추가)
st.subheader("📺 테니스장 예약 방법 가이드")
video_url = "https://www.youtube.com/watch?v=6s5f_25_qWI"
st.video(video_url)
st.caption("출처: 유튜브 가이드 영상")
st.markdown("---")

# 4. 테니스장 위치 지도 (추가 기능)
st.subheader("📍 고양시 주요 테니스장 위치")

# 테니스장 좌표 데이터 (실제 위도, 경도 기반)
map_data = pd.DataFrame({
    'name': ['성저테니스장', '관산 실내 테니스장', '훼릭스테니스장', '토당시립테니스장', '산장테니스장'],
    'lat': [37.6825, 37.7111, 37.6473, 37.6263, 37.5895],
    'lon': [126.7432, 126.8626, 126.8615, 126.8282, 126.8761]
})

# 지도 표시
st.map(map_data)
st.caption("지도를 확대/축소하여 정확한 위치를 확인하세요.")
st.markdown("---")

# 5. 테니스장 예약 링크 버튼
st.subheader("🔗 빠른 예약 링크")

tennis_courts = {
    "성라 테니스장 (덕양구)": "https://www.gytennis.or.kr/views/299",
    "대화 테니스장 (일산서구)": "https://www.gytennis.or.kr/views/300",
    "중산 테니스장 (일산동구)": "https://www.gytennis.or.kr/views/301",
    "토당 테니스장 (덕양구)": "https://www.gytennis.or.kr/views/302",
    "화정 테니스장 (덕양구)": "https://www.gytennis.or.kr/views/303",
    "고양체육관 테니스장": "https://yeyak.gys.or.kr/"
}

col1, col2 = st.columns(2)
court_names = list(tennis_courts.keys())

with col1:
    for name in court_names[:3]:
        if st.button(name, use_container_width=True):
            st.info(f"👉 [{name} 예약하러 가기]({tennis_courts[name]})")

with col2:
    for name in court_names[3:]:
        if st.button(name, use_container_width=True):
            st.info(f"👉 [{name} 예약하러 가기]({tennis_courts[name]})")

# 6. 추가 안내
st.markdown("---")
with st.expander("❓ 자주 묻는 질문"):
    st.write("- **예약은 언제 열리나요?** 보통 매월 말 공지사항을 통해 다음 달 예약 일정이 올라옵니다.")
    st.write("- **고양시민 할인이 되나요?** 네, 신분증 지참 시 관내 거주자 할인이 적용되는 곳이 많습니다.")

st.caption("© 2026 Goyang Tennis Helper")
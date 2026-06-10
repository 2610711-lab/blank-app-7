import streamlit as st
import random

# 1. 퀴즈 데이터 설정
agreements = ['람사르 협약', '몬트리올 의정서', '교토 협약', '런던 협약', '바젤 협약', '파리 협정']
country = ['이란', '캐나다', '일본', '영국', '스위스', '프랑스']

# 2. 세션 상태(Session State) 초기화
# 페이지가 새로고침되어도 문제 순서와 현재 진행 상황을 기억하기 위함입니다.
if 'quiz_order' not in st.session_state:
    st.session_state.quiz_order = list(range(len(country)))
    random.shuffle(st.session_state.quiz_order)
    st.session_state.current_index = 0  # 현재 풀고 있는 문제의 위치 (0부터 시작)
    st.session_state.score = 0          # 맞춘 개수

# 앱 제목 및 소개
st.title("🌍 환경 협약 - 국가 매칭 퀴즈")
st.write("제시되는 환경 협약이 체결되었거나 관련이 깊은 국가의 이름을 맞혀보세요!")
st.markdown("---")

# 퀴즈 진행 중일 때
if st.session_state.current_index < len(country):
    # 현재 풀 차례인 문제의 인덱스 가져오기
    current_i = st.session_state.quiz_order[st.session_state.current_index]
    
    # 문제 표시
    st.subheader(f"문제 {st.session_state.current_index + 1} / {len(country)}")
    st.info(f"**'{agreements[current_i]}'**에 관련된 국가 이름은 무엇일까요?")
    
    # 사용자 입력 폼 (Enter를 누르거나 제출 버튼을 누르면 작동)
    with st.form(key='quiz_form', clear_on_submit=True):
        user_answer = st.text_input("정답 입력", placeholder="국가 이름을 입력하세요.")
        submit_button = st.form_submit_button(label="정답 제출")
        
    if submit_button:
        # 공백 제거 후 정답 비교
        if user_answer.strip() == country[current_i]:
            st.success("🎉 정답입니다!")
            st.session_state.score += 1
        else:
            st.error(f"❌ 오답입니다! (정답은 **{country[current_i]}**입니다.)")
            
        # 다음 문제로 넘어가기 위해 인덱스 1 증가
        st.session_state.current_index += 1
        
        # 다음 문제로 넘어가기 위한 버튼 생성 (결과를 사용자가 읽고 넘어갈 수 있도록)
        st.button("다음 문제 풀기 ➡️")

# 모든 문제를 다 풀었을 때 결과 화면
else:
    st.balloons() # 축하 효과
    st.success("🎉 모든 문제를 다 풀었습니다! 고생하셨습니다 :)")
    st.metric(label="최종 점수", value=f"{st.session_state.score} / {len(country)}")
    
    # 퀴즈 다시하기 버튼
    if st.button("🔄 퀴즈 다시 도전하기"):
        del st.session_state.quiz_order
        del st.session_state.current_index
        del st.session_state.score
        st.rerun()
    
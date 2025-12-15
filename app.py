import streamlit as st
import google.generativeai as genai

# [1. 기본 페이지 설정]
st.set_page_config(
    page_title="우리 고장 해결사 🦋",
    page_icon="🏘️",
    layout="wide"
)

# --------------------------------------------------------------------------
# [API 키 설정] 
# 아래 따옴표("") 안에 선생님의 키가 쏙 들어가 있어야 합니다.
# --------------------------------------------------------------------------
api_key = "AIzaSyD9yfwWS0kzS5yHBzqgaNzS2rZHf8MT0BA" 

try:
    genai.configure(api_key=api_key)
except Exception as e:
    st.error(f"API 키 설정 오류: {e}")

# [모델 설정]
model = genai.GenerativeModel('gemini-flash-latest')

# [세션 상태 초기화] - 기억력 장치
if 'step1_done' not in st.session_state:
    st.session_state.step1_done = False
if 'first_policy' not in st.session_state:
    st.session_state.first_policy = ""
if 'first_result' not in st.session_state:
    st.session_state.first_result = ""

# [2. 사이드바 디자인]
with st.sidebar:
    st.header("🔑 수업 도우미")
    st.info("""
    **🎓 활동 순서:**
    1. **정책 제안**: 우리 마을을 바꿀 정책을 입력해요.
    2. **나비효과 확인**: 예상치 못한 부작용을 확인해요.
    3. **정책 수정**: 부작용을 해결할 방법을 제안하고 칭찬을 받아요!
    """)
    if st.button("🔄 처음부터 다시 하기"):
        st.session_state.step1_done = False
        st.session_state.first_result = ""
        st.rerun()

# [3. 메인 화면 구성]
st.title("🦋 우리 고장 해결사: 나비효과 시뮬레이터")

# 1단계: 정책 입력
st.subheader("1단계: 내가 시장이 되어 우리 마을을 바꿔볼까요? 🚀")

disabled_status = st.session_state.step1_done 

user_policy = st.text_input(
    label="정책 입력",
    placeholder="예: 모든 자동차를 없애고 자전거만 타게 하자!",
    value=st.session_state.first_policy if st.session_state.step1_done else "",
    disabled=disabled_status
)

if not st.session_state.step1_done:
    if st.button("미래로 떠나보기 🚀", type="primary"):
        if not user_policy:
            st.warning("잠깐! 정책을 먼저 적어주세요. ✍️")
        elif "AIza" not in api_key: # 키 확인
            st.error("🚨 코드 16번째 줄의 api_key에 따옴표(\")가 잘 있는지 확인해주세요!")
        else:
            with st.spinner("⏳ 1년 뒤 미래로 뉴스를 수신 중..."):
                try:
                    prompt_1 = f"""
                    당신은 초등학생 대상 뉴스 앵커입니다. 
                    정책: "{user_policy}"
                    이 정책 시행 1년 뒤 상황을 보도하세요.
                    형식:
                    1. **📰 [속보] 헤드라인** (재미있게)
                    2. **☀️ 긍정적인 변화** (2문장)
                    3. **☁️ 예상치 못한 나비효과(문제점)** (2문장, 학생들이 해결해야 할 과제 제시)
                    """
                    response = model.generate_content(prompt_1)
                    st.session_state.first_result = response.text
                    st.session_state.first_policy = user_policy
                    st.session_state.step1_done = True
                    st.rerun()
                except Exception as e:
                    st.error(f"오류 발생: {e}")

# 결과 화면 및 2단계(수정)
if st.session_state.step1_done:
    st.markdown("---")
    st.success("✅ 1년 뒤 뉴스 도착!")
    st.markdown(st.session_state.first_result)
    
    st.markdown("---")
    st.subheader("💡 2단계: 부작용을 해결해볼까요?")
    st.markdown(f"위 뉴스에서 **☁️ 예상치 못한 나비효과**를 보셨나요? 이를 해결할 아이디어를 내주세요!")
    
    solution = st.text_input("보완책 입력", placeholder="예: 전기차 전용 경고음을 만들어서 사고를 막아요!")
    
    if st.button("수정안 제출하고 칭찬받기 🏅"):
        if not solution:
            st.warning("해결 방법을 적어주세요!")
        else:
            with st.spinner("🎤 앵커가 속보를 준비 중입니다..."):
                try:
                    # -------------------------------------------------------
                    # [수정된 부분] 4학년 눈높이에 맞춘 프롬프트
                    # -------------------------------------------------------
                    prompt_2 = f"""
                    당신은 초등학교 4학년 학생들을 위한 밝고 명랑한 '어린이 뉴스 앵커'입니다.
                    절대로 어려운 한자어(예: 기우, 간과, 치밀한, 혁신적인 등)를 쓰지 마세요.
                    쉬운 우리말과 이모지를 섞어서 아주 신나게 말해야 합니다.

                    [상황]
                    우리 마을 시장님(학생)이 아까 발생한 문제(나비효과)를 해결하기 위해
                    "{solution}" 라는 아주 멋진 해결책을 냈습니다!

                    [미션]
                    1. **폭풍 칭찬**: 시장님의 아이디어가 얼마나 기발하고 따뜻한지 친구에게 말하듯 칭찬해주세요.
                    2. **행복한 결말**: 이 해결책 덕분에 마을 사람들이 얼마나 기뻐하는지, 구체적인 장면(표정, 행동)을 묘사해주세요.
                    3. **마무리**: "우리 시장님 최고!"라는 느낌으로 훈훈하게 끝맺어 주세요.
                    """
                    # -------------------------------------------------------
                    response_2 = model.generate_content(prompt_2)
                    st.success("🎉 와우! 시장님의 지혜로 마을이 다시 행복해졌어요! 🎊")
                    st.markdown(response_2.text)
                    st.balloons()
                except Exception as e:
                    st.error(f"오류 발생: {e}")

# 하단 푸터
st.markdown("---")
st.caption("AI-TPACK Project | 초등 사회과 수업 도구")
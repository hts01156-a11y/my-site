import random  # 무작위 숫자를 만드는 도구 불러오기
from pathlib import Path  # 파일 위치를 다루는 도구 불러오기
import streamlit as st  # Streamlit을 불러오고 st라고 부르기
from PIL import Image  # 그림을 자르는 도구 불러오기

MAX_NUMBER = 100  # 가장 큰 숫자
MAX_TRIES = 7  # 기회의 수
PICTURE = Path(__file__).parent / "goblin.png"  # 이 파일 옆에 있는 도깨비 그림

WARNINGS = [  # 도깨비가 가까워질수록 바뀌는 문구
    "멀리서 방망이 끄는 소리가 들립니다...",
    "발소리가 들리기 시작했어요.",
    "도깨비가 이쪽을 봤습니다!",
    "점점 빨라지고 있어요. 서두르세요!",
    "바로 저기까지 왔어요!",
    "숨소리가 들립니다. 이제 정말 위험해요!",
    "코앞이에요! 마지막 기회입니다!",
]


def new_game():  # 새 게임을 준비하는 묶음
    st.session_state.answer = random.randint(1, MAX_NUMBER)  # 정답을 정해서 기억하기
    st.session_state.history = []  # 입력한 숫자와 힌트 기록 비우기
    st.session_state.result = "진행 중"  # 게임 상태 기억하기


def show_scene(number):  # 도깨비 장면 하나를 보여주는 묶음
    if PICTURE.exists():  # 그림 파일이 있다면
        sheet = Image.open(PICTURE)  # 장면 9개가 세로로 이어진 그림 열기
        height = sheet.height // 9  # 장면 하나의 높이 구하기
        st.image(sheet.crop((0, height * number, sheet.width, height * (number + 1))))  # 필요한 장면만 잘라서 보여주기
    else:  # 그림이 없다면
        st.title("👹" * (number + 1))  # 오류 대신 이모지 보여주기


if "answer" not in st.session_state:  # 앱을 처음 열었다면
    new_game()  # 새 게임 시작하기

tries = len(st.session_state.history)  # 지금까지 시도한 횟수
level = tries * 6 // max(MAX_TRIES - 1, 1)  # 도깨비가 얼마나 가까운지(0~6)
finished = st.session_state.result != "진행 중"  # 게임이 끝났는지 확인하기

st.title("👹 도깨비 업다운")  # 큰 제목
st.write(f"도깨비가 오기 전에 1부터 {MAX_NUMBER}까지 숫자 중 정답을 맞히세요!")  # 안내 문장

if st.session_state.result == "성공":  # 맞혔다면
    show_scene(8)  # 해가 뜨고 도깨비가 도망가는 장면
    st.success(f"정답은 {st.session_state.answer}! {tries}번 만에 도깨비를 쫓아냈어요.")  # 축하 메시지
    st.balloons()  # 풍선 띄우기
elif st.session_state.result == "실패":  # 기회를 다 썼다면
    show_scene(7)  # 도깨비에게 잡힌 장면
    st.error(f"잡혔다! 정답은 {st.session_state.answer}이었습니다.")  # 정답 알려주기
else:  # 아직 게임 중이라면
    show_scene(level)  # 지금 거리에 맞는 장면
    st.write(f":orange[**{WARNINGS[level]}**]")  # 거리에 맞는 문구
    st.write("남은 기회: " + "❤️" * (MAX_TRIES - tries) + "🖤" * tries)  # 남은 기회를 하트로 보여주기
    if tries > 0:  # 한 번이라도 입력했다면
        st.header(st.session_state.history[-1])  # 마지막 힌트를 크게 보여주기

guess = st.number_input("숫자를 입력하세요.", 1, MAX_NUMBER, MAX_NUMBER // 2, disabled=finished)  # 숫자 입력칸

if st.button("확인", type="primary", disabled=finished):  # 확인을 누르면
    if guess < st.session_state.answer:  # 정답보다 작다면
        hint = "UP ⬆️"  # 더 큰 숫자라고 알려주기
    elif guess > st.session_state.answer:  # 정답보다 크다면
        hint = "DOWN ⬇️"  # 더 작은 숫자라고 알려주기
    else:  # 정답과 같다면
        hint = "정답 🎉"  # 정답이라고 알려주기
    st.session_state.history.append(f"{guess} → {hint}")  # 숫자와 힌트를 기록하기
    if guess == st.session_state.answer:  # 맞혔다면
        st.session_state.result = "성공"  # 성공으로 바꾸기
    elif len(st.session_state.history) >= MAX_TRIES:  # 기회를 다 썼다면
        st.session_state.result = "실패"  # 실패로 바꾸기
    st.rerun()  # 바뀐 내용으로 화면 다시 그리기

st.button("다시 하기", on_click=new_game)  # 누르면 새 게임 시작하기

if tries > 0:  # 기록이 있다면
    st.write("입력한 숫자: " + ", ".join(st.session_state.history))  # 지금까지의 기록 보여주기

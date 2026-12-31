import random  # 무작위로 뽑는 도구 불러오기
import time  # 잠깐 기다리는 도구 불러오기
from pathlib import Path  # 파일 위치를 다루는 도구 불러오기
from urllib.parse import quote  # 한글을 주소에 쓸 수 있게 바꾸는 도구 불러오기
import streamlit as st  # Streamlit을 불러오고 st라고 부르기

PICTURE = Path(__file__).parent / "arcade.svg"  # 이 파일 옆에 있는 오락실 그림

MENUS = {  # 종류별 메뉴 목록
    "한식": ["비빔밥", "김밥", "제육볶음"],
    "중식": ["짜장면", "마라탕", "마파두부"],
    "일식": ["우동", "가츠동", "초밥"],
    "분식": ["떡볶이", "오뎅"],
}

ICONS = {  # 메뉴마다 슬롯에 나올 이모지
    "비빔밥": "🍚", "김밥": "🍙", "제육볶음": "🥩",
    "짜장면": "🍝", "마라탕": "🍲", "마파두부": "🥘",
    "우동": "🍜", "가츠동": "🍛", "초밥": "🍣",
    "떡볶이": "🔥", "오뎅": "🍢",
}

LINES = {  # 메뉴마다 나오는 한마디(둘 중 하나)
    "비빔밥": ["고민까지 싹 비벼 버리세요.", "냉장고 속 나물들이 드디어 한 팀이 됐습니다."],
    "김밥": ["한 줄로 시작해서 세 줄로 끝날 예정.", "꽁다리는 먼저 집는 사람이 임자!"],
    "제육볶음": ["밥 한 공기로는 어림없습니다.", "실패 확률 0%. 점심계의 치트키."],
    "짜장면": ["흰옷 입은 사람, 각오하세요.", "단무지 리필 버프가 적용됩니다."],
    "마라탕": ["혀에게 미리 사과하세요.", "재료를 담다 보면 어느새 만 오천 원."],
    "마파두부": ["두부가 이렇게 뜨거울 일인가요?", "밥 위에 얹는 순간 게임 끝."],
    "우동": ["국물 한 입에 체력이 30 회복됩니다.", "후루룩 소리는 크게 낼수록 맛있습니다."],
    "가츠동": ["바삭함과 촉촉함이 동시에 레벨 업!", "이기고 싶은 날의 든든한 한 그릇."],
    "초밥": ["오늘은 나에게 조금 비싸도 됩니다.", "접시 탑 쌓기 미니게임이 시작됩니다."],
    "떡볶이": ["스트레스에 매운맛 콤보 공격!", "국물에 튀김 찍을 준비 되셨나요?"],
    "오뎅": ["종이컵 국물은 무한 리필 아이템.", "꼬치 개수는 비밀로 해 드릴게요."],
}

LOADING = [  # 돌아가는 동안 나오는 문구
    "🪙 동전 투입 완료...", "🔍 위장 상태 스캔 중...", "📡 꼬르륵 신호 감지!",
    "🧠 어제 먹은 메뉴 분석 중...", "🍳 주방 서버에 접속 중...", "🎲 운명의 숟가락 던지는 중...",
    "⚡ 식욕 게이지 충전 중...", "👀 거의 다 왔습니다...",
]


def draw(state, icon):  # 오락기 그림을 만드는 묶음
    if not PICTURE.exists():  # 그림 파일이 없다면
        return None  # 그림 없이 진행하기
    svg = PICTURE.read_text(encoding="utf-8")  # 그림 파일 읽기
    svg = svg.replace("STATE", state).replace("PICK", icon)  # 상태와 이모지 바꿔 넣기
    return svg.replace("</svg>", f"<!-- {st.session_state.count} --></svg>")  # 매번 새로 돌게 번호 붙이기


if "pick" not in st.session_state:  # 앱을 처음 열었다면
    st.session_state.pick = None  # 아직 뽑힌 메뉴 없음
    st.session_state.line = ""  # 아직 한마디 없음
    st.session_state.count = 0  # 돌린 횟수 0번

screen = st.empty()  # 오락기 그림이 들어갈 자리
kind = st.radio("스테이지 선택", ["전체", "한식", "중식", "일식", "분식"], horizontal=True)  # 종류 고르기
spin = st.button("🕹️ 메뉴 뽑기", type="primary")  # 뽑기 버튼
message = st.empty()  # 문구가 들어갈 자리
result = st.empty()  # 결과가 들어갈 자리

if kind == "전체":  # 전체를 골랐다면
    candidates = MENUS["한식"] + MENUS["중식"] + MENUS["일식"] + MENUS["분식"]  # 모든 메뉴 합치기
else:  # 한 종류를 골랐다면
    candidates = MENUS[kind]  # 그 종류의 메뉴만 가져오기

if spin:  # 버튼을 누르면
    choices = [m for m in candidates if m != st.session_state.pick]  # 방금 나온 메뉴 빼기
    if not choices:  # 메뉴가 하나뿐이라 남은 게 없다면
        choices = candidates  # 원래 목록을 그대로 쓰기
    st.session_state.pick = random.choice(choices)  # 하나를 뽑아서 기억하기
    st.session_state.line = random.choice(LINES.get(st.session_state.pick, ["오늘의 선택입니다!"]))  # 한마디 고르기
    st.session_state.count += 1  # 돌린 횟수 1 늘리기

pick = st.session_state.pick  # 기억해 둔 메뉴 꺼내기
icon = ICONS.get(pick, "🍽️") if pick else "❓"  # 메뉴에 맞는 이모지 고르기

if spin:  # 방금 버튼을 눌렀다면
    state = "spin"  # 돌아가는 그림
elif pick:  # 전에 뽑은 메뉴가 있다면
    state = "stop"  # 멈춘 그림
else:  # 아직 안 뽑았다면
    state = "idle"  # 기다리는 그림

picture = draw(state, icon)  # 오락기 그림 만들기
if picture:  # 그림이 있다면
    screen.image(picture)  # 그림 보여주기
else:  # 그림이 없다면
    screen.title("🎰 오늘 뭐 먹지?")  # 오류 대신 제목 보여주기

if spin:  # 방금 버튼을 눌렀다면
    for text in random.sample(LOADING, 3):  # 문구 세 개를 골라 차례로
        message.write(f":orange[**{text}**]")  # 문구 보여주기
        time.sleep(1)  # 1초 기다리기
    message.empty()  # 문구 지우기

if pick:  # 뽑힌 메뉴가 있다면
    with result.container(border=True):  # 테두리가 있는 상자에 결과 넣기
        st.header(f"{icon} {pick}")  # 메뉴를 큰 글씨로 보여주기
        st.write(st.session_state.line)  # 메뉴에 맞는 한마디
        url = "https://map.naver.com/p/search/" + quote(pick)  # 네이버 지도 검색 주소 만들기
        st.link_button("🗺️ 네이버 지도에서 찾기", url)  # 누르면 지도로 이동
        if st.session_state.count >= 10:  # 열 번 넘게 돌렸다면
            st.caption(f"{st.session_state.count}번째... 이쯤 되면 점심시간이 끝나요!")
        elif st.session_state.count >= 5:  # 다섯 번 넘게 돌렸다면
            st.caption(f"{st.session_state.count}번째예요. 사실 먹고 싶은 게 따로 있죠?")
        elif st.session_state.count >= 3:  # 세 번 넘게 돌렸다면
            st.caption(f"벌써 {st.session_state.count}번째! 슬슬 운명을 받아들여 보세요.")
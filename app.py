from pathlib import Path  # 파일 위치를 다루는 도구 불러오기
import streamlit as st  # Streamlit을 불러오고 st라고 부르기

st.set_page_config(page_title="하윤의 디지털 명함", page_icon="🎧", layout="wide")  # 탭 제목, 아이콘, 넓은 화면

folder = Path(__file__).parent  # app2.py가 들어 있는 폴더
photo = folder / "profile.png"  # 고양이 캐릭터 그림의 위치
banner = folder / "banner.png"  # 맨 위 배너 그림의 위치

with st.sidebar:  # 여기부터 들여쓴 줄은 왼쪽 사이드바에 넣기
    if photo.exists():  # 캐릭터 그림이 있다면
        st.image(str(photo), width=200)  # 그림을 너비 200px로 보여주기
    else:  # 그림이 없다면
        st.title("🐱")  # 오류 대신 고양이 이모지 보여주기
    st.header("하윤")  # 이름
    st.write("고양이 같은 ESTJ")  # 나를 짧게 소개하는 말
    st.write(":orange-badge[음악] :orange-badge[산책] :orange-badge[노을]")  # 주황색 이름표 세 개
    st.link_button("📷 인스타그램 구경가기", "https://www.instagram.com/hayo0ng_/")  # 누르면 인스타그램으로 이동

if banner.exists():  # 배너 그림이 있다면
    st.image(str(banner))  # 맨 위에 배너 보여주기

st.title(":orange[이어폰] 없이는 못 사는 하윤")  # 큰 제목(일부 글자는 주황색)
st.write("  \n안녕하세요. 노래 한 곡 듣는 동안 천천히 둘러보세요.")  # 인사말 첫 번째 줄
st.write("제 디지털 명함에 오신 걸 환영합니다.")  # 인사말 두 번째 줄

left, right = st.columns([2, 1])  # 본문을 2:1 너비의 두 열로 나누기

with left:  # 왼쪽 넓은 열
    with st.container(border=True):  # 테두리가 있는 상자
        st.subheader("🌇 자기소개")  # 상자 제목
        st.write(":orange[음악을 들으며 하루를 보내는 하윤]입니다.")  # 소개 첫 번째 문장
        st.write("이어폰을 귀에 꽂고 주변을 구경하며 하염없이 걷는 걸 좋아합니다.")  # 소개 두 번째 문장
    with st.container(border=True):  # 테두리가 있는 상자
        st.subheader("🎬 내가 좋아하는 영상")  # 상자 제목
        st.video("https://youtu.be/FgMp3m1q_wo")  # 유튜브 영상 보여주기

with right:  # 오른쪽 좁은 열
    with st.container(border=True):  # 테두리가 있는 상자
        st.subheader("🌙 취미")  # 상자 제목
        st.write("🎵 음악 듣기")  # 취미 1
        st.write("🍰 카페 가기")  # 취미 2
        st.write("📖 책 읽기")  # 취미 3
    with st.container(border=True):  # 테두리가 있는 상자
        st.subheader("🐾 성격")  # 상자 제목
        st.write("고양이 같은 성격이라는 말을 많이 듣습니다.")  # 성격 소개
    with st.container(border=True):  # 테두리가 있는 상자
        st.subheader("✨ MBTI")  # 상자 제목
        st.write("ESTJ")  # 내 MBTI를 크게 보여주기
# ===== 추가한 기능: 오늘의 기분 =====
# ===== 추가한 기능: 오늘의 기분 =====
with st.container(border=True):  # 테두리가 있는 상자
    st.subheader("🎶 오늘의 기분")  # 상자 제목
    mood = st.radio("지금 기분을 골라 주세요.", ["좋음", "보통", "지침"], index=1, horizontal=True)  # 기분 고르기(처음 값은 보통)
    if mood == "좋음":  # 좋음을 골랐다면
        st.write("신나는 노래를 크게 틀고 걸어 보세요!")  # 노래 추천
        text = "좋은 날의 노래는 오래 기억에 남습니다. 오늘 들은 첫 곡을 기억해 두세요.  \n언젠가 다시 들으면 오늘이 떠오를 거예요."  # 좋음 문구
    elif mood == "보통":  # 보통을 골랐다면
        st.write("잔잔한 노래와 함께 동네를 한 바퀴 걸어 보세요.")  # 노래 추천
        text = "특별한 일이 없는 날도 괜찮습니다. 늘 걷던 길도 노래가 바뀌면 다르게 보입니다.  \n오늘은 한 번도 안 들어 본 곡을 골라 보세요."  # 보통 문구
    else:  # 둘 다 아니라면(지침)
        st.write("오늘은 조용한 노래를 들으며 푹 쉬어 가세요.")  # 노래 추천
        text = "오늘 하루도 고생 많으셨습니다. 아무것도 하지 않는 시간도 필요합니다.  \n노래 한 곡이 끝날 때까지만 가만히 쉬어 보세요."  # 지침 문구
    st.write("")  # 줄바꿈 첫 번째
    st.write("")  # 줄바꿈 두 번째
    face = str(photo) if photo.exists() else "🐱"  # 말하는 얼굴(그림이 없으면 이모지)
    with st.chat_message("하윤", avatar=face):  # 채팅처럼 고양이 얼굴 옆에 말 보여주기
        st.write(f":orange[*{text}*]")  # 문구를 주황색 기울임 글씨로 보여주기
# ===== 추가한 기능 끝 =====
st.caption("🎧 AI와 함께 만든 하윤의 디지털 명함")  # 맨 아래 작은 글씨
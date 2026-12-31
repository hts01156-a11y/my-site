from pathlib import Path  # 파일 위치를 다루는 도구 불러오기
import streamlit as st  # Streamlit을 불러오고 st라고 부르기

folder = Path(__file__).parent.parent / "images"  # app.py 옆에 있는 images 폴더

NAMES = {  # 파일 이름마다 보여줄 설명(없으면 파일 이름 그대로)
    "poster": "영화 포스터",
    "title": "제목 화면",
    "cat": "주인공 고양이",
    "scene1": "1컷 · 왜 아직도 깜깜하지?",
    "scene2": "2컷 · 일어나, 새해야!",
    "scene3": "3컷 · 새해 복 많이 받아요!",
}

st.title("🖼️ 갤러리")  # 큰 제목
st.write("영상 '새해를 깨우는 법'의 포스터와 장면 그림입니다.")  # 안내 문장
st.caption("AI(Google Flow)로 만든 그림입니다.")  # AI로 만들었다고 밝히기

pictures = []  # 그림을 담을 목록
if folder.exists():  # images 폴더가 있다면
    for file in sorted(folder.iterdir()):  # 파일을 이름 순서대로 하나씩 보면서
        if file.suffix.lower() in [".png", ".jpg", ".jpeg", ".webp"]:  # 그림 파일이라면
            pictures.append(file)  # 목록에 넣기

if not pictures:  # 그림이 하나도 없다면
    st.info("아직 그림이 없어요. images 폴더에 그림을 넣어 주세요.")  # 안내하기

columns = st.columns(3)  # 화면을 세 열로 나누기
for number, file in enumerate(pictures):  # 그림을 하나씩 보면서
    caption = NAMES.get(file.stem, file.name)  # 보여줄 설명 고르기
    columns[number % 3].image(str(file), caption=caption)  # 왼쪽부터 차례로 넣기

from datetime import date, datetime, time, timedelta  # 시각을 계산하는 도구 불러오기
from itertools import combinations, permutations, product  # 가능한 조합과 순서를 만드는 도구 불러오기
from math import cos, hypot, radians  # 거리를 계산하는 도구 불러오기
from urllib.parse import quote  # 한글을 주소에 쓸 수 있게 바꾸는 도구 불러오기
import pydeck as pdk  # 지도를 그리는 도구 불러오기(Streamlit과 함께 설치됨)
import streamlit as st  # Streamlit을 불러오고 st라고 부르기

TOWNS = {  # 동네별 출발지와 장소 / 장소: (종류, 위도, 경도)
    "망원동": {
        "출발지": {"망원역": (37.5561, 126.9101), "합정역": (37.5496, 126.9139)},
        "장소": {
            "올웨이즈어거스트 로스터스": ("카페", 37.5561, 126.9035),
            "픽트로스터리 망원점": ("카페", 37.5559, 126.9073),
            "카인들리": ("카페", 37.5547, 126.9045),
            "카페 공명 망원책빵": ("카페", 37.5557, 126.9087),
            "티노마드": ("카페", 37.5569, 126.9047),
            "우이그": ("카페", 37.5570, 126.9015),
            "독백": ("빈티지", 37.5530, 126.9065),
            "망원빈티지": ("빈티지", 37.5544, 126.9038),
            "제로스페이스": ("소품샵", 37.5545, 126.9038),
            "낭만낭낭 망원": ("소품샵", 37.5569, 126.9046),
            "메리모어": ("소품샵", 37.5508, 126.9074),
            "이후북스": ("책방", 37.5556, 126.9019),
            "스캐터 북스": ("책방", 37.5543, 126.9086),
            "오시 망원본점": ("맛집", 37.5552, 126.9077),
            "파동": ("맛집", 37.5552, 126.9078),
            "스키야 망원": ("맛집", 37.5550, 126.9060),
            "망원시장": ("산책", 37.5559, 126.9063),
            "망리단길": ("산책", 37.5536, 126.9060),
            "망원한강공원": ("산책", 37.5528, 126.8986),
        },
    },
    "연남동": {
        "출발지": {"홍대입구역": (37.5572, 126.9245), "가좌역": (37.5686, 126.9149)},
        "장소": {
            "누크녹": ("카페", 37.5625, 126.9258),
            "터틀힙 연남": ("카페", 37.5598, 126.9206),
            "센트럴사이트 연남점": ("카페", 37.5616, 126.9268),
            "코리코 카페": ("카페", 37.5650, 126.9247),
            "연트럴빈티지": ("빈티지", 37.5610, 126.9241),
            "4F vintage": ("빈티지", 37.5578, 126.9247),
            "보라앤드": ("소품샵", 37.5630, 126.9254),
            "리훈맨션": ("소품샵", 37.5636, 126.9235),
            "서점 리스본": ("책방", 37.5660, 126.9200),
            "어쩌다 책방": ("책방", 37.5647, 126.9238),
            "서양면옥 연남점": ("맛집", 37.5609, 126.9257),
            "플롭 연남": ("맛집", 37.5619, 126.9256),
            "미쁘동": ("맛집", 37.5621, 126.9262),
            "경의선숲길": ("산책", 37.5613, 126.9229),
        },
    },
    "성수동": {
        "출발지": {"성수역": (37.5446, 127.0559), "서울숲역": (37.5436, 127.0446)},
        "장소": {
            "5to7": ("카페", 37.5461, 127.0433),
            "터틀힙 성수": ("카페", 37.5485, 127.0463),
            "보카도버터 성수": ("카페", 37.5430, 127.0556),
            "까치화방 성수점": ("카페", 37.5462, 127.0658),
            "성수율": ("카페", 37.5403, 127.0600),
            "성수 빈티지": ("빈티지", 37.5450, 127.0538),
            "빈티지산타 성수": ("빈티지", 37.5429, 127.0563),
            "폭스빈티지 서울숲": ("빈티지", 37.5475, 127.0427),
            "포인트오브뷰": ("소품샵", 37.5434, 127.0514),
            "포셋 성수": ("소품샵", 37.5478, 127.0413),
            "레퍼토리": ("소품샵", 37.5428, 127.0550),
            "비주얼 콜렉트": ("책방", 37.5420, 127.0579),
            "파이프그라운드 서울숲": ("맛집", 37.5444, 127.0439),
            "서우": ("맛집", 37.5457, 127.0424),
            "서울숲": ("산책", 37.5443, 127.0374),
            "연무장길": ("산책", 37.5425, 127.0555),
        },
    },
}

THEMES = {  # 테마: (들를 장소의 종류, 한마디)
    "🧥 빈티지 사냥": (["빈티지", "빈티지", "카페"], "세상에 하나뿐인 옷을 찾고, 커피로 마무리."),
    "🍰 달달 충전": (["카페", "카페", "산책"], "당이 떨어지면 효율도 떨어집니다."),
    "🎀 소품 털기": (["소품샵", "소품샵", "카페"], "구경만 한다고 했지만 이미 손에 들고 있을 예정."),
    "📖 조용한 하루": (["책방", "산책", "카페"], "이어폰 끼고 혼자 걷기 좋은 코스예요."),
    "🍳 든든 한 바퀴": (["맛집", "소품샵", "산책"], "밥 먹고, 구경하고, 걸어서 소화까지."),
}

ICONS = {"빈티지": "🧥", "카페": "🍰", "소품샵": "🎀", "책방": "📖", "맛집": "🍳", "산책": "🌇"}  # 종류별 이모지
FAVORITES = ["빈티지", "카페"]  # 추천할 때 먼저 보여줄 종류
SPEED = {"걷기": 70, "자전거": 200}  # 1분에 가는 거리(미터)
DETOUR = 1.3  # 길이 구불구불한 만큼 거리를 1.3배로 계산하기


def minutes(a, b, spots, way):  # 두 장소 사이의 예상 이동 시간을 구하는 묶음
    lat1, lon1 = spots[a]  # 첫 번째 장소의 위치
    lat2, lon2 = spots[b]  # 두 번째 장소의 위치
    up = (lat2 - lat1) * 111000  # 남북으로 떨어진 거리(미터)
    side = (lon2 - lon1) * 111000 * cos(radians(lat1))  # 동서로 떨어진 거리(미터)
    return hypot(up, side) * DETOUR / SPEED[way]  # 거리를 속도로 나눠 시간 구하기


def total(route, spots, way):  # 동선 전체의 이동 시간을 더하는 묶음
    return sum(minutes(a, b, spots, way) for a, b in zip(route, route[1:]))


def leg_times(route, spots, way):  # 화면에 보여줄 구간별 시간을 구하는 묶음
    return [max(1, round(minutes(a, b, spots, way))) for a, b in zip(route, route[1:])]  # 적어도 1분으로 하기


def make_course(kinds, wanted, places, start, spots, way, turn):  # 테마에 맞는 코스를 짜는 묶음
    need = list(kinds)  # 테마에 필요한 종류
    for name in wanted:  # 꼭 가고 싶은 곳을 하나씩 보면서
        if places[name][0] in need:  # 테마에 맞는 종류라면
            need.remove(places[name][0])  # 그 자리는 이미 채운 걸로 치기
    groups = []  # 남은 자리에 넣을 후보들
    for kind in dict.fromkeys(need):  # 남은 종류를 하나씩 보면서
        names = [n for n in places if places[n][0] == kind and n not in wanted]  # 그 종류의 장소 찾기
        groups.append(list(combinations(names, min(need.count(kind), len(names)))))  # 고를 수 있는 조합 만들기
    courses = []  # 만들어 본 코스들
    for picks in product(*groups):  # 모든 장소 조합을 하나씩 보면서
        stops = list(wanted) + [n for group in picks for n in group]  # 들를 장소 정하기
        routes = [[start, *order] for order in permutations(stops)]  # 가능한 순서 모두 만들기
        times = [total(route, spots, way) for route in routes]  # 순서마다 이동 시간 구하기
        best = min(times)  # 가장 짧은 시간
        courses.append({"route": routes[times.index(best)], "time": best, "worst": max(times)})  # 기록하기
    courses.sort(key=lambda course: course["time"])  # 이동 시간이 짧은 코스부터 줄 세우기
    return courses[turn % len(courses)]  # 이번에 보여줄 코스 고르기


def nearby(route, places, spots, way):  # 가는 길에 들를 만한 곳을 찾는 묶음
    found = []  # 찾은 장소를 담을 목록
    for name in places:  # 모든 장소를 하나씩 보면서
        if name not in route:  # 코스에 없는 곳이라면
            extra, a, b = min(  # 가장 조금 돌아가는 구간 찾기
                (minutes(a, name, spots, way) + minutes(name, b, spots, way) - minutes(a, b, spots, way), a, b)
                for a, b in zip(route, route[1:])
            )
            if extra <= 5:  # 5분 안으로만 더 걸린다면
                found.append((extra, name, a, b))  # 추천 목록에 넣기
    found.sort(key=lambda tip: (places[tip[1]][0] not in FAVORITES, tip[0]))  # 좋아하는 종류를 먼저, 그다음 가까운 순서로
    return found[:5]  # 다섯 곳만 돌려주기


def draw_map(route, spots):  # 지도를 그리는 묶음
    points = [{"pos": [spots[n][1], spots[n][0]], "num": str(i) if i else "S", "name": n} for i, n in enumerate(route)]
    st.pydeck_chart(pdk.Deck(
        initial_view_state=pdk.ViewState(
            latitude=sum(p["pos"][1] for p in points) / len(points),  # 지도 가운데 위도
            longitude=sum(p["pos"][0] for p in points) / len(points),  # 지도 가운데 경도
            zoom=14.3,  # 확대 정도
        ),
        layers=[
            pdk.Layer("PathLayer", [{"path": [p["pos"] for p in points]}], get_path="path", get_color=[240, 163, 94], width_min_pixels=4),
            pdk.Layer("ScatterplotLayer", points, get_position="pos", get_fill_color=[181, 82, 63], get_radius=1, radius_min_pixels=15, pickable=True),
            pdk.Layer("TextLayer", points, get_position="pos", get_text="num", get_size=17, get_color=[255, 255, 255]),
        ],
        tooltip={"text": "{name}"},  # 점에 마우스를 올리면 이름 보여주기
    ), height=380)


if "plan" not in st.session_state:  # 앱을 처음 열었다면
    st.session_state.plan = None  # 아직 짠 코스가 없다고 적어 두기
    st.session_state.turn = 0  # 다른 코스 보기를 누른 횟수

st.title("🧭 헛걸음 제로")  # 큰 제목
st.write("동네만 고르세요. 테마별로 가장 덜 걷는 코스를 짜 드릴게요.")  # 안내 문장

town = st.selectbox("동네 (필수)", list(TOWNS), index=None, placeholder="어디로 갈까요?")  # 동네 고르기
if town is None:  # 동네를 아직 안 골랐다면
    st.info("동네를 고르면 시작할 수 있어요.")  # 안내하기
    st.stop()  # 여기서 멈추기

places = TOWNS[town]["장소"]  # 고른 동네의 장소들
starts = TOWNS[town]["출발지"]  # 고른 동네의 출발지들
spots = {**starts, **{name: info[1:] for name, info in places.items()}}  # 이름으로 위치를 찾는 목록

wanted = st.multiselect(  # 꼭 가고 싶은 곳 고르기
    "꼭 가고 싶은 곳 (안 골라도 돼요, 최대 3곳)", list(places), max_selections=3,
    format_func=lambda name: f"{ICONS[places[name][0]]} {name}", placeholder="없으면 비워 두세요", key=f"wanted_{town}",
)
left, right = st.columns(2)  # 화면을 두 열로 나누기
start = left.selectbox("출발지", list(starts))  # 출발지 고르기
way = right.radio("이동 방법", list(SPEED), horizontal=True)  # 이동 방법 고르기
leave = left.time_input("출발 시각", time(13, 0))  # 출발 시각 정하기
stay = right.number_input("한 곳에 머무는 시간(분)", 0, 180, 40, step=10)  # 머무는 시간 정하기

choice = (town, tuple(wanted), start, way)  # 코스에 영향을 주는 조건 모음
make = left.button("코스 짜기", type="primary")  # 코스 짜기 버튼
again = right.button("다른 장소로 다시 짜기")  # 다시 짜기 버튼

if make or again:  # 둘 중 하나를 누르면
    st.session_state.turn = st.session_state.turn + 1 if again else 0  # 다시 짜기면 다음 코스, 아니면 처음부터
    courses = {  # 테마마다 코스 하나씩 짜기
        theme: make_course(kinds, wanted, places, start, spots, way, st.session_state.turn)
        for theme, (kinds, _) in THEMES.items()
    }
    st.session_state.plan = {"choice": choice, "courses": courses}  # 결과 기억하기

plan = st.session_state.plan  # 기억해 둔 결과 꺼내기
if plan is None:  # 아직 결과가 없다면
    st.stop()  # 여기서 멈추기
if plan["choice"] != choice:  # 코스를 짠 뒤에 조건을 바꿨다면
    st.info("조건이 바뀌었어요. '코스 짜기'를 다시 눌러 주세요.")  # 안내하기
    st.stop()  # 여기서 멈추기

st.divider()  # 구분선
theme = st.radio(  # 볼 코스 고르기
    "테마를 골라 보세요.", list(THEMES), horizontal=True,
    format_func=lambda name: f"{name} (이동 {sum(leg_times(plan['courses'][name]['route'], spots, way))}분)",
)
course = plan["courses"][theme]  # 고른 테마의 코스
route = course["route"]  # 방문 순서

st.subheader(f"{town} {theme} 코스")  # 코스 이름
st.write(f":orange[*{THEMES[theme][1]}*]")  # 테마 한마디

moves = leg_times(route, spots, way)  # 구간마다 걸리는 시간
finish = datetime.combine(date.today(), leave) + timedelta(minutes=sum(moves) + stay * len(moves))  # 끝나는 시각
one, two, three = st.columns(3)  # 숫자를 보여줄 세 열
one.metric("총 이동 시간", f"약 {sum(moves)}분")  # 이동 시간
two.metric("아낀 시간", f"최대 {round(course['worst'] - course['time'])}분")  # 가장 나쁜 순서와 비교
three.metric("끝나는 시각", f"{finish:%H:%M}")  # 끝나는 시각

draw_map(route, spots)  # 지도 보여주기
st.caption("선은 방문 순서예요. 이동 시간은 거리로 계산한 예상이라 실제와 다를 수 있고, 아낀 시간은 같은 장소를 가장 비효율적인 순서로 돌 때와 비교한 값이에요.")

now = datetime.combine(date.today(), leave)  # 출발 시각부터 시작하기
st.write(f"**{now:%H:%M}** 🚩 {start} 출발")  # 출발 보여주기
for number, (name, move) in enumerate(zip(route[1:], moves), start=1):  # 장소를 하나씩 보면서
    now += timedelta(minutes=move)  # 이동 시간 더하기
    with st.container(border=True):  # 테두리가 있는 상자
        info, link = st.columns([3, 1])  # 설명과 버튼 자리 나누기
        heart = " · 내가 고른 곳 💛" if name in wanted else ""  # 직접 고른 곳 표시
        info.write(f"**{now:%H:%M}** · {number}번 {ICONS[places[name][0]]} **{name}**{heart}")  # 장소 보여주기
        info.caption(f"{way} 약 {move}분 이동 · {stay}분 머물기")  # 이동과 머무는 시간
        link.link_button("네이버 지도", "https://map.naver.com/p/search/" + quote(f"{town} {name}"))  # 지도 버튼
    now += timedelta(minutes=stay)  # 머무는 시간 더하기

tips = nearby(route, places, spots, way)  # 추천 장소 찾기
if tips:  # 추천할 곳이 있다면
    st.subheader("✨ 가는 길에 들를 만한 곳")  # 중간 제목
    for extra, name, a, b in tips:  # 추천 장소를 하나씩 보면서
        more = "거의 안 돌아가요" if extra < 0.5 else f"약 {round(extra)}분만 더 걸려요"  # 더 걸리는 시간
        st.write(f"{ICONS[places[name][0]]} **{name}** · {a} → {b} 사이 · :orange[{more}]")

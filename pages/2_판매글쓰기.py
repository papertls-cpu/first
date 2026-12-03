import streamlit as st
import sqlite3 as db
import model

conn = db.connect("마켓.db")
cur = conn.cursor()
cur.execute("PRAGMA foreign_keys = ON")

if "로그인한유저" not in st.session_state:
    st.session_state["로그인한유저"] = None

if st.session_state["로그인한유저"] == None:
    st.warning("로그인부터 하세요.")
    st.page_link("main.py",label="로그인하러 가기")
    st.stop()
mem = st.session_state["로그인한유저"]
st.write(mem)



cur.execute("""
    create table if not exists 판매글(
        글번호 integer primary key autoincrement,
        제목 text not null,
        내용 text not null,
        사용개월 integer check(사용개월 between 0 and 36),
        박스여부 integer check(박스여부 in (0, 1)),
        색상번호 integer check(색상번호 between 1 and 5),
        가격 integer check(가격>=0 and 가격%1000 = 0),
        예측가격 integer,
        상태 text default('판매중') check(상태 in ('판매중', '예약중', '판매완료')),
        작성시간 text default(datetime('now','localtime')),
        회원번호 not null,
        foreign key (회원번호) references 회원(회원번호)
    )
""")

title = st.text_input("제목")
text = st.text_area("내용")
month = st.number_input("사용개월",value=0, min_value=0, max_value=36)
box = int(st.checkbox("박스 있음"))
color = st.number_input("색상번호",value=1,min_value=1,max_value=5)
price = st.number_input("가격",value=0,min_value=0,step=1000)
X_real = model.pd.DataFrame({
    "사용개월":[month],
    "색상번호":[color],
    "박스여부":[box]
})
y_real = int(model.model.predict(X_real)[0])
st.metric("AI 예측 시세",f"{y_real:,}원")
stat = st.selectbox("상태",["판매중","예약중","판매완료"])




if st.button("글쓰기"):
    if price%1000 != 0:
        st.warning("가격은 1000원 단위로 입력하세요.")
    elif title and text:
        cur.execute("""
            insert into 판매글(제목,내용,사용개월,박스여부,색상번호,가격,예측가격,상태,회원번호)
            values (?,?,?,?,?,?,?,?,?)
        """,(title,text,month,box,color,price,stat,mem[0]))
        conn.commit()
        st.success("게시글 등록 완료")
    else:
        st.warning("제목과 내용을 입력하세요.")

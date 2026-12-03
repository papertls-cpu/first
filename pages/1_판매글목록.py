import sqlite3 as db
import streamlit as st

conn = db.connect("마켓.db")
cur = conn.cursor()
cur.execute("PRAGMA foreign_keys = ON")

if "로그인한유저" not in st.session_state:
    st.session_state["로그인한유저"] = None
if st.session_state["로그인한유저"] == None:
    st.warning("로그인을 먼저 해주세요.")
    st.page_link("main.py",label="로그인하러 가기")
    st.stop()

mem = st.session_state["로그인한유저"]
st.write(mem)

cur.execute("""
    select 
        판매글.글번호,
        판매글.제목,
        판매글.가격,
        회원.이름,
        판매글.상태,
        판매글.작성시간
    from
        판매글
    join 회원
    on 판매글.회원번호 = 회원.회원번호
""")

tlist = cur.fetchall()

for num, title, price, name, stat, time in tlist:
    with st.container(border=True):
        st.subheader(f"[{stat}] {title}")
        st.write(f"**가격 :{price}원**, 작성자: {name}")
        st.caption(f"작성시간: {time}")
        if st.button("보기"):
            st.session_state["글번호"] = num
            st.switch_page("pages/3_판매글상세.py")
         
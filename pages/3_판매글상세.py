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
num = st.session_state["글번호"]

cur.execute("""
    select
        판매글.제목,
        판매글.내용,
        판매글.사용개월,
        판매글.박스여부,
        판매글.색상번호,
        판매글.가격,
        판매글.예측가격,
        판매글.상태,
        판매글.작성시간,
        회원.이름,
        회원.회원번호
    from
        판매글
    join 회원
    on 판매글.회원번호 = 회원.회원번호
    where 판매글.글번호 = ?
""",(num,))
post = cur.fetchone()
if post == None:
    st.write("아직 글이 없습니다.")
    st.stop()

title, text, month, box, color, price, ai_price, stat, time, name, mem_num = post

st.header(f"{stat} {title}")
st.subheader(f"{price:,}원")
st.write(ai_price)
st.write(name)
st.caption(time)
if box == 1:
    st.write(f"박스 있음, 색상번호 {color}번")
else:
    st.write(f"박스 없음, 색상번호 {color}번")
st.divider()
st.write(text)
if mem[0] == mem_num:
    with st.button("가격 수정"):
        new_price = st.number_input("수정할 가격", value=price, min_value=0, step= 1000)
        if st.button("가격 수정 완료"):
            if new_price%1000 != 0:
                st.warning("가격은 1000원 단위로 입력하세요.")
            else:    
                cur.execute("""
                    update 판매글
                    set 가격 = ?
                    where 글번호 = ?
                    and 회원번호 = ?        
                """,(new_price,num,mem[0]))
                conn.commit()
                st.rerun()

    with st.popover("상태 변경"):
        new_stat = st.selectbox("변경할 상태",["판매중","예약중","판매완료"])
        if st.button("상태 변경 완료"):
            cur.execute("""
                update 판매글
                set = ? 
                where 글번호 =?
                and 회원번호 =?
                """,(new_stat,num,mem[0]))
            conn.commit()
            st.rerun

    if st.button("삭제"):
        cur.execute("""
            delete from 판매글
            where 글번호 = ?
            and 회원번호 = ?       
    """,(num,mem[0]))
        conn.commit()

else:
    cur.execute("""
        create table if not exist 찜(
            찜번호 integer primary key autoincrement,
            회원번호 integer not null unique,
            글번호 integer not null unique,
            찜한시간 text default(datetime('now','localtime',))
        )
    """)
    st.button("찜하기")
    st.button("찜 취소")
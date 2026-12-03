import streamlit as st
import sqlite3 as db

conn = db.connect("마켓.db")
cur = conn.cursor()

cur.execute("""
    create table if not exists 회원(
        회원번호 integer primary key autoincrement,
        아이디 text not null unique,
        비밀번호 text not null,
        이름 text not null
    )
""")

tab1, tab2 = st.tabs(["로그인","회원가입"])

if "로그인한유저" not in st.session_state:
    st.session_state["로그인한유저"] = None

with tab1:
    ide = st.text_input("아이디",key="login_id").strip()
    pw = st.text_input("비밀번호",type="password",key= "login_password").strip()
    if st.button("로그인"):
        if ide and pw:
            cur.execute("""
                select *
                from 회원
                where 아이디 = ?
                and 비밀번호 = ?
                """,(ide,pw))
            mem = cur.fetchone()
            if mem == None:
                st.warning("회원가입을 먼저 해주세요")
            else:
                st.session_state["로그인한유저"] = mem
                st.switch_page("pages/1_판매글목록.py")
                
        else:
            st.warning("아이디와 비밀번호를 확인하세요.")
with tab2:
    nid = st.text_input("아이디", key="new_id").strip()
    npw = st.text_input("비밀번호", type="password", key="new_password")
    nna = st.text_input("이름",key="new_name")
    if st.button("회원가입"):
        if nid and npw and nna:
            cur.execute("""
                select *
                from 회원
                where 아이디 = ?
            """,(nid,))
            nmem = cur.fetchone()
            if nmem == None:
                cur.execute("""
                    insert into 회원(아이디,비밀번호,이름)
                    values (?,?,?)
                """,(nid,npw,nna))
                conn.commit()
                st.success("회원가입이 완료되었습니다.")
            else:
                st.warning("이미 있는 아이디입니다.")
        else:
            st.warning("값을 정확하게 입력하세요.")

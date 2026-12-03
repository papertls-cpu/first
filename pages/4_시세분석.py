import pandas as pd
import streamlit as st
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

data = pd.read_csv("시세데이터.csv")

X = data[["사용개월","색상번호","박스여부"]]
y = data["가격"]

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

model = LinearRegression()
model.fit(X_train,y_train)
answer = model.predict(X_test)

baseline = sum(y_train)/len(y_train)
bl_answer = [baseline] * len(y_test)
bl_mae = mean_absolute_error(y_test,bl_answer)
mae = mean_absolute_error(y_test,answer)

st.title("AI 시세분석 (공부용 40건 / 시험용 10건)")
st.write("베이스라인 MAE :",round(bl_mae,1))
st.write("모델 MAE :",round(mae,1))

st.write("모델이 찾은 규칙")
st.write(f"기본 가격 : {round(model.intercept_,1)}원")

for a, b in zip(X,model.coef_):
    if a == "박스여부":
        st.write(f"박스가 있으면 {round(b,1)}원")
    else:
        st.write(a, f"1 오르면 가격 {round(b,1)}원")
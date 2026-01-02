import streamlit as st
import joblib
import numpy as np


model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")
le = joblib.load("Labelencoder.pkl")  

# Sidebar inputs
st.sidebar.title("Passenger Info")
pclass = st.sidebar.selectbox("Pclass", [1, 2, 3])
sex = st.sidebar.selectbox("Sex", ["male", "female"])
age = st.sidebar.slider("Age", 0, 100, 30)
sibsp = st.sidebar.number_input("Siblings/Spouses Aboard", 0, 10, 0)
parch = st.sidebar.number_input("Parents/Children Aboard", 0, 10, 0)
fare = st.sidebar.number_input("Fare", 0.0, 600.0, 50.0)
embarked = st.sidebar.selectbox("Embarked", ["C", "Q", "S"])

# Manual mapping (if you didn't export encoders with labels)
sex_map = {"male": 0, "female": 1}
embarked_map = {"C": 0, "Q": 1, "S": 2}

# Transform input to model format
input_data = np.array([[pclass, sex_map[sex], age, sibsp, parch, fare, embarked_map[embarked]]])

# Scale input
scaled_input = scaler.transform(input_data)

# Predict
prob = model.predict_proba(scaled_input)[0][1]
pred = model.predict(scaled_input)[0]

# Output
st.write(f"### Prediction: {'Survived' if pred == 1 else 'Did Not Survive'}")
st.write(f"**Probability of survival:** {prob:.2%}")

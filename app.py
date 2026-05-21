import streamlit as st

st.title("🏥 BMI Calculator")
st.write("Check your Body Mass Index instantly!")

name = st.text_input("Enter your name:")
weight = st.number_input("Enter your weight (kg):", min_value=1.0)
height = st.number_input("Enter your height (cm):", min_value=1.0)

if st.button("Calculate BMI"):
    height_m = height / 100
    bmi = weight / (height_m ** 2)
    
    st.write(f"Hello {name}! Your BMI is: **{bmi:.2f}**")
    
    if bmi < 18.5:
        st.warning("⚠️ Underweight")
    elif bmi < 25:
        st.success("✅ Normal weight")
    elif bmi < 30:
        st.warning("⚠️ Overweight")
    else:
        st.error("❌ Obese")
    
    st.info("Always consult a doctor for health advice!")

import streamlit as st

#title of the app
st.title("Simple BMI calculator")

# Input weight in kilograms
weight = st.number_input("Enter your weight (kg):c", min_value=0.0, format="%.2f")

#Input height format selection
height_unit= st.radio("Select your height unit: ",['Centimeters', 'Meters', 'Feet'])

#Input height based on selected unit
height = st.number_input(f"Enter your height ({height_unit.lower()}):", min_value=0.0, format="%.2f")

#Calculate BMI when the button is pressed
if st.button("Calculate BMI"):
    try:
        #Convert height to meters based on selected unit
        if height_unit == 'Centimeters':
            height_m = height / 100
        elif height_unit == 'Feet':
            height_m = height / 3.28
        else:
            height_m = height
        # Prevent division by zero
        if height_m <= 0:
            st.error("Height must be greater than zero.")
        else:
            bmi = weight / (height_m ** 2)
            st.success(f"Your BMI is {bmi:.2f}")
        #BMI interpretation
        if bmi < 16:
            st.error("You are extremely underweight")
        elif 16 <= bmi < 18.5:
            st.warning("You are underweight")
        elif 18.5 <= bmi < 25:
            st.success("You are healthy")
        elif 25 <= bmi < 30:
            st.warning("You are extremely overweight")
        else:
            st.error("You are Extremely overweight")
    except:
        st.error("please enter  valid numeric values")
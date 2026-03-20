import streamlit as st
import matplotlib.pyplot as plt

# Title
st.title("🌍 EcoConnect - Carbon Footprint Calculator")

# User Inputs
name = st.text_input("Enter your name")
city = st.text_input("Enter your city")

travel = st.number_input("Daily travel (km)", min_value=0)
electricity = st.number_input("Electricity usage (units)", min_value=0)

food = st.selectbox("Food habit", ["Vegetarian", "Non-Vegetarian"])

# Button
if st.button("Calculate Footprint"):

    # Calculation
    travel_co2 = travel * 0.2
    electricity_co2 = electricity * 0.5
    
    if food == "Vegetarian":
        food_co2 = 1
    else:
        food_co2 = 2

    total_co2 = travel_co2 + electricity_co2 + food_co2

    # Show Result
    st.subheader(f"🌍 Total CO₂: {total_co2:.2f} kg/day")

    # Eco Score
    if total_co2 < 10:
        score = 90
    elif total_co2 < 20:
        score = 70
    else:
        score = 40

    st.write(f"🌱 Eco Score: {score}/100")

    # Pie Chart
    labels = ['Travel', 'Electricity', 'Food']
    values = [travel_co2, electricity_co2, food_co2]

    fig, ax = plt.subplots()
    ax.pie(values, labels=labels, autopct='%1.1f%%')
    st.pyplot(fig)

    # Suggestions
    st.subheader("💡 Suggestions")

    if travel_co2 > 10:
        st.write("🚍 Use public transport to reduce emissions")

    if electricity_co2 > 10:
        st.write("💡 Reduce AC usage and switch off unused devices")

    if total_co2 < 10:
        st.write("🌱 Great job! You are eco-friendly")

    # Leaderboard (Sample Data)
    users = [
        {"name": "A", "co2": 50},
        {"name": "B", "co2": 30},
        {"name": "C", "co2": 20}
    ]

    if name != "":
        users.append({"name": name, "co2": total_co2})

    sorted_users = sorted(users, key=lambda x: x["co2"])

    st.subheader("🏆 Leaderboard")

    for i, user in enumerate(sorted_users):
        st.write(f"{i+1}. {user['name']} - {user['co2']} kg CO₂")
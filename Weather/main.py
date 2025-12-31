import streamlit as st
import plotly.express as px
from backend import get_data
st.title("Weather for next 5 days")
place=st.text_input("Place :")
days=st.slider("Forecast Days", min_value=1, max_value=5, help="Select the number of forecasted days")
option=st.selectbox("Select data to view ", ("Temperature","Sky"))

st.subheader(f"{option} for the next {days} days in {place}")


if place:
    try:    
        list_content=get_data(place,days)
        list_dates=[x["dt_txt"] for x in list_content]
        if option=='Temperature':
            list_temp=[x["main"]["temp"] /10 for x in list_content]
            figure=px.line(x=list_dates,y=list_temp, labels={"x":"Date", "y":"Temperature (C)"})
            st.plotly_chart(figure)
        if option=="Sky":
            list_sky=[x["weather"][0]["main"] for x in list_content]
            list_sky_img=[f"images/{x.lower()}.png" for x in list_sky]
            print(list_sky_img)
            st.image(list_sky_img, width=115,caption=list_dates)
    except KeyError:
        st.write("This place doesn't exist please enter a valid city")

import pandas as pd
import streamlit as st
import streamlit_option_menu
from streamlit_option_menu import option_menu
from numpy.random import default_rng as rng

@st.cache_data
def get_df():
  a = [1,2,4]
  b = [3,1,7]
  return pd.DataFrame({"a": a, "b": b})

with st.sidebar:
    selected = option_menu(
        menu_title = "Main Menu",
        options = ["Home", "More Resources", "Contact Us"],
        icons = ["house",  "book", "envelope"],
        menu_icon = "cast",
        default_index = 0
    )
    st.write("Please log in before continuing your journey:")
    user = st.text_input("Enter your username:")
    if st.button('Log in'):
        st.write(f"Welcome back, {user}!")

if selected == "Home":
    st.title("My Apps")
    st.header("This is an example of a homepage built with Streamlit :streamlit:")
    st.subheader(":red[Current Update] of Our Users")

    map_data = pd.DataFrame(
        rng(0).standard_normal((1000, 2)) / [50, 50] + [37.76, -122.4],
        columns=['lat', 'lon']
    )
    st.map(map_data, latitude="lat", longitude="lon")

    st.subheader("This is the day-by-day visits")
    st.line_chart(get_df())

if selected == "More Resources":
    st.header(":rainbow[Documentations] :open_book:")
    st.write("The documentations of Streamlit can be found at the link below")
    st.markdown("✅ Access the docs [here](https://docs.streamlit.io/)")
    
    st.subheader("Several Examples")
    st.write("You can take a look at the Streamlit Gallery and use them as your reference")
    st.markdown(":file_folder: Access the Gallery [here](https://streamlit.io/gallery)")
    st.markdown("For Dashboard, you can refer to [Seattle Weather Dashboard](https://demo-seattle-weather.streamlit.app/?ref=streamlit-io-gallery-science-technology), :page_with_curl: See the code [here](https://github.com/streamlit/demo-seattle-weather/blob/main/streamlit_app.py)")

    st.subheader("There are some cool [emojis](https://streamlit-emoji-shortcodes-streamlit-app-gwckff.streamlit.app/) :sunglasses: you can use as well")

if selected == "Contact Us":
    st.header("For further inquiries, please reach me")
    st.markdown("Send a message to [florence.leony@eng.maranatha.edu](mailto:florence.leony@eng.maranatha.edu)")

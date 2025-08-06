import streamlit as st

# Import Custom Module
import ttp_core as twc

##############Interface##################

# Define Page Setup
st.set_page_config(page_title="TweetiePie", page_icon="🐣")
st.title("TweetiePie")
st.subheader("Sweet Tweets, Just a Tap Away!")

# Define Interface Elements
twt_query = st.text_area("Got a thought? Type it in and let TweetiePie bake up your perfect tweet!")
twt_process = st.button("Tweetify")

# Handle User Input
if twt_process:
    if twt_query is None or twt_query == "":
        st.info("Nothing to Work on...⚠️⚠️⚠️")

    else:
        with st.spinner("Baking...🔄🔄🔄"):
            result = twc.generate_result(twt_query)
        st.info("Here's your Tweet...✅✅✅")
        st.markdown(result)
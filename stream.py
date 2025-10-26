import streamlit as st
from main import number2words

st.set_page_config(page_title="Num 2 Words", layout="centered", page_icon="🔢")
st.title("_Number to Words :blue[Converter]_  🔢")
st.markdown(
    """This app converts a given number into its word representation.
    Enter an integer and click :blue['_Converter_'] to see the result.
    """
)

number = st.number_input(":blue[_Enter a number:_]", min_value=0, step=1, max_value=1000000000000)
if st.button(":blue[Convert]"):
    words = number2words(number)
    st.success(f"The number {number:,} in words is:\n\n**{words}**")

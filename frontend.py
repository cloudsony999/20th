import streamlit as st

st.header('MY STREAMLIT APP')
st.subheader('Streamlit is good!!!')

st.markdown("*Streamlit is amazing!!!*")
st.markdown("**Streamlit is amazing!!!**")

st.markdown("""
            1. TV
            2. RADIO
            3. HOME THEATER
            """)
st.markdown("**MY ITEMS!!!**")
st.markdown("""
            - TV
            - RADIO
            - HOME THEATER
            """)

st.title('I love streamlit :heart_eyes: :100:')

st.title(':green[We] :red[all love] :violet[streamlit]')

st.code("""
    //Hello in C
        #include <stdio.h>
        int main(){
        printf("Hello");
        return 0;
        }
        """,language='c')

import seaborn as sns

df=sns.load_dataset('tips')

st.dataframe(df)





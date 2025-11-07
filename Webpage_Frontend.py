import streamlit as st
import os 
from Webpage_BackEnd import *

def main():

    st.set_page_config(page_title="Clause Lookup",layout="wide",page_icon="🦈")
    st.title('PDF Clause Lookup 🦈')

    policy_query= st.text_input("Enter the health issue, age or symptoms here:")

    # st.text_area(f"{text}")
    st.divider()

    pdf= st.file_uploader("Please upload your PDF file here:",type="pdf")
    submit= st.button("Search Clause")

    if submit and pdf is not None:
        with open(pdf.name, "wb") as f:
            f.write(pdf.getbuffer())

        final_response = clause_finder(pdf.name,policy_query)
        st.write(f"The closes matching Policy Clause is:{final_response}" )


if __name__ == '__main__':
    main()



# to run >> "streamlit run webpage.py"
#46M, knee surgery, Pune, 3-month policy
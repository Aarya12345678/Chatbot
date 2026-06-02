import streamlit as st
from groq import Groq
import os
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
from streamlit_chat import message 

def api_calling(prompt):
    try:
        response=client.chat.completions.create (
            model="openai/gpt-oss-120b",
            messages=[{"role":"user","content":prompt}],
            temperature=0.5,
            max_tokens=200
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"
st.title("ChatBot")
if 'user_input' not in st.session_state:
    st.session_state['user_input']=[]
if 'openai_response' not in st.session_state:
    st.session_state['openai_response']=[]
def get_text():
    return st.text_input("Write here",key="input")
    
user_input=get_text()
if user_input:
    output=api_calling(user_input)
    st.session_state.user_input.append(user_input)
    st.session_state.openai_response.append(output)
message_history=st.empty()
if st.session_state['user_input']:
    for i in range(len(st.session_state['user_input'])- 1 , -1 , -1 ):
            message(st.session_state["user_input"][i],key=str(i),is_user=True,avatar_style='avataaars')
            message(st.session_state['openai_response'][i],avatar_style="miniavs",is_user=False,key=str(i)+"_bot")
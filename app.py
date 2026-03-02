# import statements goes here
import streamlit as st 
import pandas as pd 
import numpy as np

# Global Variables goes here.
LOREM = "Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, when an unknown printer took a galley of type and scrambled it to make a type specimen book. It has survived not only five centuries, but also the leap into electronic typesetting, remaining essentially unchanged. It was popularised in the 1960s with the release of Letraset sheets containing Lorem Ipsum passages, and more recently with desktop publishing software like Aldus PageMaker including versions of Lorem Ipsum."

# Functions goes here
def side_panel():
    with st.sidebar:
        if st.button('Login'):
            popop()
        menu_options = [
            'Home',
            'Example 1 (Text Output)',
            'Example 2 (Text Inputs)',
            'Example 3 (Color Picker)',
            'Example 4 (Calendar)',
            'Example 5 (Dataframe)', # advanced
            'About'
        ]
        
        select_menu = st.radio('', menu_options)
        return select_menu

@st.dialog('Login Here')
def popop():
    username = st.text_input('Username')
    password = st.text_input("Password", type='password')
    is_clicked = st.button('Login')    

def home():
    st.markdown('### Lorem Ipsum')
    st.text(LOREM)

def about():
    st.text('Copyright @ 2026, Designed and Developeb by Team Babybunso')
    st.caption('Systems INtegration 40-A')

def ex1():
    st.write('# Hello, Streamlit!')
    st.markdown('### Hello, Streamlit!')
    st.title("Hello, *World!* :sunglasses:")
    st.header("Hello, *World!* :sunglasses:")
    st.subheader("Hello, *World!* :sunglasses:")
    st.caption("Hello, *World!* :sunglasses:")

def ex2():
    username = st.text_input('Username')
    email = st.text_input('Email')
    password = st.text_input("Password", type='password')
    is_clicked = st.button('Login')

    if is_clicked:
        if username == 'babybunso' and password == '1234':
            st.success('Login susccessful.')
        else:
            st.error('Login failed.')

    topics = [
        'AI', 'Programming', 'CI/CD', 'Cloud Computing'
    ]

    st.radio('Select a Topic', topics)
    st.selectbox('Select a Topic', topics)
    st.multiselect('Select Topic/s', topics)

def ex3():
    selected_color = st.color_picker('Select a color')
    st.subheader(f'You have selected color {selected_color}')

def ex4():
    dt1 = st.date_input('Start Date')
    dt2 = st.date_input('End Date') 
    st.subheader(f'Transaction starts in {dt1} and ends in {dt2}')

def ex5():
    df = pd.read_csv('data.csv') 
    st.dataframe(df)


# Business Logics +
# App goes here
menu = side_panel()
st.header(menu)

if menu == 'Home':
    home()
elif menu == 'About':
    about()
elif menu == 'Example 1 (Text Output)':
    ex1()
elif menu == 'Example 2 (Text Inputs)':
    ex2()
elif menu ==  'Example 3 (Color Picker)':
    ex3()
elif menu == 'Example 4 (Calendar)':
    ex4()
elif menu == 'Example 5 (Dataframe)':
    ex5()
else:
    st.warning('Page is under construction')





























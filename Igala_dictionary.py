import streamlit as st
igala_dict ={
'Good morning' : 'Ólodudu',
     'Good afternoon': 'Oroka',
     'Good evning' : 'Olane',
    'House' : 'unyi',
    'Snail' : 'Igbi',
    'Examination' : 'Anwago',
    'Cutlass' : 'Opia',
    'pig' : 'Óko',
    'Market' : 'Aja',
    'Hand' : 'Owo',
    'Leg' : 'Ere',
    'Head' : 'Oji',
    'Bed' : 'Ate',
    'Shirt' : 'Afe',
    'Trouser' : 'Ichaka',
    'Thunder' : 'Akpabana',
    'Cloud' : 'Akpa',
    'Bible' : 'Otakida',
    'Moon' : 'Ochu',
    'Sun' : 'Olu'
}

st.title(' English to Igala Dictionary')
user_word = st.text_input('Enter an Igala word: ')
word = user_word.strip().capitalize()

if word:
    if word in igala_dict:
        st.success(f'The Igala word for **word** is **{igala_dict[word]}** ')
    else:
        st.error('Word not found in the dictioary.Please try another one.')
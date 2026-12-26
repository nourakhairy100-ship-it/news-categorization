import streamlit as st

from model.predict import inference

st.title('News Categorization')
text = st.text_area('Paste an English news headline or summary')

if st.button('Predict'):
    if not text.strip():
        st.warning('Please enter some text')
    else:
        result = inference(text)
        st.success(f'Category: {result[0][0]} ({result[0][1]:.0%})')
        for name, p in result[:3]:
            st.write(name, f'{p:.0%}')
            st.progress(float(p))

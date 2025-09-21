import streamlit as st
import requests

API_URL = st.secrets.get('API_URL', 'http://localhost:8000')

st.title('Automated Resume Relevance Checker')

resume = st.file_uploader('Upload Resume (.pdf, .docx)', type=['pdf','docx'])
jd = st.file_uploader('Upload Job Description (.pdf, .docx)', type=['pdf','docx'])

if st.button('Analyze'):
    if not resume or not jd:
        st.error('Please upload both files')
    else:
        files = {
            'resume': (resume.name, resume.getvalue(), resume.type),
            'jd': (jd.name, jd.getvalue(), jd.type),
        }
        with st.spinner('Analyzing...'):
            resp = requests.post(f'{API_URL}/analyze', files=files)
            if resp.status_code == 200:
                data = resp.json()
                st.metric('Relevance Score', f"{data['score']}%", delta=None)
                st.write('Verdict:', data['verdict'])
                st.write('Missing Skills:', data.get('missing_skills'))
                st.json(data)
            else:
                st.error(f'Error: {resp.status_code} {resp.text}')

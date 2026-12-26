import os
import streamlit as st
from sarvamai import SarvamAI
from sarvamai.play import save

client = SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"])

voices = {
    "Telugu": ("te-IN", "kavitha_te_conversation"),
    "Hindi": ("hi-IN", "simran_hi_conversation"),
    "English": ("en-IN", "simran_en_customer"),
}

st.title("Scam Shield")
msg = st.text_area("Paste the message here")
clip = st.file_uploader("Or upload a call recording (under 30 seconds)", type=["wav", "mp3"])
language = st.selectbox("Voice language", list(voices))

if st.button("Check"):
    if clip:
        heard = client.speech_to_text.transcribe(
            file=(clip.name, clip.getvalue(), clip.type),
            model="saaras:v4",
        )
        msg = heard.transcript
        st.write("Heard:", msg)

    if not msg:
        st.warning("Paste a message or upload a recording first.")
        st.stop()

    prompt = (
        "You help elderly people spot scams. Say if this is SAFE, SUSPICIOUS "
        "or SCAM, give the reason and what to do next. Use under 60 words of "
        f"plain text, no symbols. Write the whole answer in {language}.\n\n" + msg
    )
    res = client.chat.completions_v2(
        model="sarvam-105b-conversations",
        messages=[{"role": "user", "content": prompt}],
    )
    answer = res.choices[0].message.content
    st.subheader(answer)

    code, speaker = voices[language]
    audio = client.text_to_speech.convert(
        text=answer[:1500],
        language_code=code,
        model="bulbul:v4-flash",
        speaker=speaker,
    )
    save(audio, "output.wav")
    st.audio("output.wav")
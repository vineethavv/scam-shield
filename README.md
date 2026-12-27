# Scam Shield

Helps elders spot scam messages and calls in Telugu, Hindi or English.

**Live app:** https://scamshield20.streamlit.app/

## Problem
Many elderly people get fake calls and messages asking for OTPs or money.

## What it does
- Checks a pasted message or a short call recording
- Says SAFE, SUSPICIOUS or SCAM and what to do next
- Reads the answer aloud

## Sarvam products used
- Saaras: speech to text
- Sarvam 105B: scam checking
- Bulbul: text to speech

## Run locally
1. pip install -r requirements.txt
2. Set the SARVAM_API_KEY environment variable
3. python -m streamlit run app.py

## Note
AI can make mistakes. Never share your OTP, and check with your bank.

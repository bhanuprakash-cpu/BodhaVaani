# BodhaVaani

*Your language. Your voice. Your learning.*

[**Open the study room**](https://bodhavaani-hkemp86czmcub6sjlzshfg.streamlit.app/) · [**Download the narrated demo (55 seconds, MP4)**](https://github.com/bhanuprakash-cpu/BodhaVaani/raw/refs/heads/main/BodhaVaani-Demo.mp4)

BodhaVaani is a multilingual study assistant. Ask a question in your own words, upload class notes or record your voice. Get an explanation in a familiar language, then test what you remember.

The narrated demo follows one Python question through a Sarvam explanation, the Listen feature, a Telugu quiz and a second attempt at a missed question.

## Try the learning loop without an API key

What does `range(4)` produce? A student who answers “1, 2, 3, 4” has the count right but the starting point wrong. BodhaVaani gives feedback, remembers the missed question and brings it back for another try.

1. Choose **Python loops** under **Explore a lesson**. Move the slider to **6** to see the output change from 0 through 5.
2. Select **Quiz me**. Switch the quiz language to **Telugu** or another supported language. You can switch back to English without losing your place.
3. Answer all three questions. Try **1, 2, 3, 4** for the first to see how BodhaVaani explains the mistake.
4. Select **View my progress** to see your accuracy, streak, weekly activity and cards due. Choose **Review now** to practise the missed question. With a perfect score you can choose **Review all** on the results screen instead.
5. Use a hint if needed, then answer from memory. The correct sequence for `range(4)` is **0, 1, 2, 3**.

**Smart revision** prioritises repeated mistakes. A missed review returns in 10 minutes. Correct answers move the next review out by 1, 3, 7, 14 and then 30 days. Missed starter questions are saved automatically. For AI-generated quizzes, you choose which cards to keep from the results screen.

**Photosynthesis** and **Coin probability** also work without a key. The starter explanations are in English and the built-in quizzes support all 11 languages. On phones, use the bottom navigation to move between **Study**, **Saved**, **Review** and **Progress**.

## Try the Telugu cricket example

Choose **Telugu**, **Beginner** and **Worked examples**. Send this question in the chat box.

> Explain a Python for loop to a beginner using a cricket over. Give one short code example that prints ball numbers 1 to 6.

The cricket example uses `range(1, 7)` to print 1 through 6. The slider uses `range(6)` to print 0 through 5. Both loops run six times.

Select **Teach it back** and explain why both loops run six times. Choose **Listen** to hear a reply, or **Save** to keep the lesson for later. You can also download text notes and generated audio.

> **Free demo** · Up to five live requests per browser per day, subject to a shared limit. The allowance resets at midnight IST. A voice question uses one request to transcribe and another to answer. Starter lessons, built-in quizzes and review cards stay available.

## Study from your own material

Use **+** in the chat box to attach a file, or use the **microphone** to ask a question. Review the extracted text or transcript before sending your question.

| Material | Supported formats | Limits |
| --- | --- | --- |
| Documents | Text-based PDF, DOCX, UTF-8 TXT | 10 MB per file, up to 20 pages per PDF |
| Audio and video | MP3, WAV, M4A, MP4, WebM, OGG, FLAC | 30 seconds and 10 MB in the free demo, 5 minutes and 50 MB with a personal key |

For a text PDF, ask a question about a particular page. When a reply includes a matching page label, select it to compare the answer with the original passage. Transcript time labels work the same way.

For video files, BodhaVaani transcribes speech from the audio track and skips the frames.

## Languages and teaching styles

Choose from English, Telugu, Hindi, Tamil, Kannada, Malayalam, Marathi, Bengali, Gujarati, Punjabi and Odia. In **Settings**, you can keep English technical terms in regional-language replies.

Choose **Beginner**, **Intermediate** or **Advanced**. The five teaching styles are **Worked examples**, **Quick answer**, **Step by step**, **Socratic questions** and **Exam revision**.

## How BodhaVaani uses Sarvam AI

| Model | What it does |
| --- | --- |
| Sarvam 105B | Explains concepts, answers follow-up questions, generates quizzes and gives feedback on your explanation |
| Saaras v4 | Transcribes voice questions and speech from uploaded audio or video |
| Bulbul v3 | Reads replies aloud and generates downloadable audio |

## Run BodhaVaani Studio locally

The app uses Python and Streamlit with an embedded HTML, CSS and JavaScript interface. With Python and Git installed, run these commands in a terminal.

```bash
git clone https://github.com/bhanuprakash-cpu/BodhaVaani.git
cd BodhaVaani
python -m pip install -r requirements.txt
python -m streamlit run BodhaVaaniStudio.py --server.address 127.0.0.1
```

Open the local URL printed in the terminal. [BodhaVaaniStudio.py](BodhaVaaniStudio.py) is the current app. The older `app.py` is still in the repository.

To use live tutoring locally, open **Settings**, enter your [personal Sarvam API key](https://indus.sarvam.ai/key-management) and select **Apply settings**. Live requests use your Sarvam credits. Keep your key out of source files, commits and screenshots.

## Privacy

Live requests send relevant text, recent chat context or audio through the app server to Sarvam. Use material you have permission to share. Saved lessons, review cards, display preferences and up to 1,000 recent quiz results stay in the current browser profile until cleared. Other people who use that profile can see them.

## About the project

[Neeradi Bhanuprakash](https://github.com/bhanuprakash-cpu) built BodhaVaani as a solo project for the **Sarvam AI Year-End Hackathon 2026** in the **Learn a New Skill** track.

Built with AI-assisted development.

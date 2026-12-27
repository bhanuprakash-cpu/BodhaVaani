# BodhaVaani

*Your language. Your voice. Your learning.*

[**Open the study room**](https://bodhavaani-hkemp86czmcub6sjlzshfg.streamlit.app/) · [**Download the narrated demo (55 seconds, MP4)**](https://github.com/bhanuprakash-cpu/BodhaVaani/raw/refs/heads/main/BodhaVaani-Demo.mp4)

A beginner might know that `range(6)` runs six times and still print the wrong numbers on a cricket scoreboard. **BodhaVaani** helps learners spot that mistake, explain it in a familiar language and test the same idea on a different problem.

## Try the cricket challenge without an API key

1. [Start the three-question challenge](https://bodhavaani-hkemp86czmcub6sjlzshfg.streamlit.app/?lesson=cricket) or select **Cricket challenge · Python** in the study room. Predict what the loop prints. Choose **1, 2, 3, 4, 5, 6** to see where your prediction differs from Python’s output.
2. Switch the quiz to **Telugu**. Your answer stays selected. Compare the two rows, then pick the loop that numbers the six legal balls of an over from 1 to 6.
3. Use that rule to label a row of seats. Choose **Retry** on the results screen for different seat numbers and a different order of choices.
4. Open **Review** to try the missed question again, or **My progress** to see your accuracy and practice streak.

**Why does `range(1, 7)` end at 6?** Choose **Teach it back** on the results screen. Type your reasoning or record it with the microphone. With live tutoring, Sarvam 105B receives your explanation and your choices from that round. You can listen to its feedback. Without live access, use the written rule and example to check your own explanation.

The challenge uses fixed rules to check the output. It never executes student code. Practice works in English and ten Indian languages. The [55-second video](https://github.com/bhanuprakash-cpu/BodhaVaani/raw/refs/heads/main/BodhaVaani-Demo.mp4) shows the companion chat lesson, audio, Telugu quiz and review flow.

## Practise another way

In **Python loops**, move the slider to 6 and check the output. In **Photosynthesis**, block the sunlight. In **Coin probability**, toss a coin ten times and compare your result to the theoretical probability. Choose **Quiz me** in any of these lessons. The three starter explanations are in English and the quizzes work in all eleven languages.

**Smart revision** prioritises repeated mistakes. A missed review returns in 10 minutes. Correct answers move the next review out by 1, 3, 7, 14 and then 30 days. Missed starter questions are saved automatically. For AI-generated quizzes, you choose which cards to keep from the results screen.

On phones, use the bottom navigation to move between **Study**, **Saved**, **Review** and **Progress**.

## Try the Telugu cricket example

Select **New lesson**. Choose **Telugu**, **Beginner** and **Worked examples**. Send this question in the chat box.

> Explain a Python for loop to a beginner using a cricket over. Give one short code example that prints ball numbers 1 to 6.

The cricket example uses `range(1, 7)` to print 1 through 6. The slider uses `range(6)` to print 0 through 5. Both loops run six times.

Select **Teach it back** and explain why both loops run six times. Choose **Listen** to hear a reply, or **Save** to keep the lesson for later. You can also download text notes and generated audio.

> **Free demo** · Up to five live requests per browser per day, subject to a shared limit. The allowance resets at midnight IST. A voice question uses one request to transcribe and another to answer. Starter lessons, built-in quizzes and review cards stay available.

## Study from your own material

Use **+** in the chat box to attach a file, or use the **microphone** to ask a question. Review the extracted text or transcript before sending your question. If the microphone permission prompt stalls, choose **Keep typing** or press Escape to return to your draft.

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

## Deployment and checks

The public study room runs on Streamlit Community Cloud from `main` with `BodhaVaaniStudio.py` as the entry point. For a new deployment, select that file and keep `requirements.txt` at the repository root. The regular URL opens the study room. Append `?lesson=cricket` for a direct link to the first question.

The built-in lessons, quizzes and review work without secrets. To sponsor a limited number of live requests, set `api_key` and an integer `daily_limit` under `[sarvam]` in the hosting dashboard’s secrets settings. Never commit real keys. The local counter uses SQLite and can reset when a host replaces its storage. For a shared counter across instances, configure both `quota_url` and `quota_token` for Upstash under the same section.

**Quick check** — Open the challenge, choose A, switch to Telugu and back, then choose A and C. Expect 2 of 3. Open **Review missed**, correct the first answer and check the next review date.

For an automated desktop and phone check, start the local server above. In a second terminal at the repository root, run the following commands. Playwright is only needed for tests.

```bash
python -m pip install playwright
python -m playwright install chromium
python smoke_test.py
```

The test uses temporary browser profiles and makes no paid AI requests. It checks the challenge link, language changes, scoring, scheduled review after reloading and the progress screen.

## Privacy

Live requests send relevant text, recent chat context, challenge answers during teach-back or audio through the app server to Sarvam. Use material you have permission to share. Saved lessons, review cards, display preferences and up to 1,000 recent quiz results stay in the current browser profile until cleared. Other people who use that profile can see them.

## About the project

[Neeradi Bhanuprakash](https://github.com/bhanuprakash-cpu) built BodhaVaani as a solo project for the **Sarvam AI Year-End Hackathon 2026** in the **Learn a New Skill** track.

Built with AI-assisted development.

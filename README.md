# Thela Hisaab — Urdu Voice Test

A small, isolated GitHub Actions project that generates two short Pakistani Urdu male voice samples using Microsoft Edge TTS.

## What it does

- Uses `ur-PK-AsadNeural` (Pakistani Urdu male voice).
- Generates a pronunciation-check sample and a conversational demo.
- Saves MP3 files as a GitHub Actions artifact.
- Does **not** generate a video, access YouTube, or upload/publish anything.

## Run it on GitHub (Android)

1. Create a new **public or private** GitHub repository named `Thela-Hisaab-Voice-Test`.
2. Upload all files and folders from this project, keeping the folder structure exactly the same.
3. Open the repository's **Actions** tab.
4. If GitHub asks, enable workflows for the repository.
5. Select **Generate Urdu Voice Test**.
6. Tap **Run workflow**, then confirm with the green **Run workflow** button.
7. Wait for the run to finish successfully.
8. Open that run and find **Artifacts** near the bottom.
9. Download `thela-hisaab-urdu-voice-test`, extract the ZIP, and play both MP3 files on your phone.

## Files

- `voice_test.py` — creates the two MP3 samples.
- `requirements.txt` — Python dependency.
- `.github/workflows/voice-test.yml` — manual GitHub Actions workflow.

## Voice settings

- Voice: `ur-PK-AsadNeural`
- Rate: `-2%`
- Pitch: `+0Hz`
- Volume: `+0%`

The output depends on the speech engine's pronunciation. This test helps us hear the result; it does not guarantee every Urdu word will be pronounced perfectly.

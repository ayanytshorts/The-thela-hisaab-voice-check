"""Generate short Pakistani Urdu voice samples with Microsoft Edge TTS.

This is an isolated voice-only test. It does not render video or upload to YouTube.
"""

import asyncio
from pathlib import Path
import edge_tts

VOICE = "ur-PK-AsadNeural"
RATE = "-2%"
PITCH = "+0Hz"
VOLUME = "+0%"
OUTPUT_DIR = Path("output")

# Sample 1 checks the words that were being mispronounced.
PRONUNCIATION_TEXT = (
    "ذرا توجہ دیں۔ کُل فَروخت کتنی ہوئی؟ "
    "روز ایک سو بیس کپ چائے بِکتی ہے۔ "
    "ایک چائے والا روز ایک سو بیس کپ چائے بیچتا ہے۔ "
    "اب پورے دن کی فَروخت اور اصل منافع کا حساب لگاتے ہیں۔"
)

# Sample 2 tests the conversational, balanced documentary delivery.
CONVERSATION_TEXT = (
    "رُکیں ذرا! مان لیں، ایک چائے والا روز ایک سو بیس کپ چائے بیچتا ہے۔ "
    "ہر کپ ساٹھ روپے کا ہے۔ لیکن دودھ، پتی، چینی اور گیس کا خرچ نکال کر، "
    "آخر میں اس کے پاس کتنا منافع بچتا ہے؟ آئیے، ذرا حساب لگاتے ہیں!"
)


async def save_sample(text: str, filename: str) -> None:
    output_path = OUTPUT_DIR / filename
    communicate = edge_tts.Communicate(
        text=text,
        voice=VOICE,
        rate=RATE,
        volume=VOLUME,
        pitch=PITCH,
    )
    await communicate.save(str(output_path))
    print(f"Created: {output_path}")


async def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    await save_sample(PRONUNCIATION_TEXT, "01-pronunciation-check.mp3")
    await save_sample(CONVERSATION_TEXT, "02-natural-conversation-demo.mp3")
    print("Voice test complete. No video or YouTube upload was performed.")


if __name__ == "__main__":
    asyncio.run(main())

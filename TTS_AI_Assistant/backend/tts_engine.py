from gtts import gTTS

def text_to_speech(text, language):

    output_path = "../audio/output.mp3"

    tts = gTTS(
        text=text,
        lang=language
    )

    tts.save(output_path)

    return output_path
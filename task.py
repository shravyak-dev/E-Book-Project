from pypdf import PdfReader
from gtts import gTTS

pdf_path = "C:/Users/User/Downloads/sample.pdf"
reader = PdfReader(pdf_path)

text =""

for page in reader.pages:
    text+=page.extract_text() + "\n"
text_to_speech=gTTS(text=text,lang='en')

text_to_speech.save("output.mp3")

print("MP3 file created successfully!")
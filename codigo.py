import PyPDF2
import pyttsx3

pdfReader = PyPDF2.PdfReader("prueba.pdf")
speaker = pyttsx3.init()
for page_num in range(len(pdfReader.pages)):
    text = pdfReader.pages[page_num].extract_text()
    speaker.say(text)
    speaker.runAndWait()
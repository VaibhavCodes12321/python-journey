from pypdf import PdfReader
reader= PdfReader("test.pdf")
with open("output.txt","w", encoding= "utf-8") as f:
    for page in reader.pages:
        text= page.extract_text()
        f.write(text)

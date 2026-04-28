import PyPDF2

pdffiles = [
    r"C:\Users\VISHESH\OneDrive\Desktop\Sample-1.pdf",
    r"C:\Users\VISHESH\OneDrive\Desktop\Sample-2.pdf"
]

merger = PyPDF2.PdfMerger()

for file in pdffiles:
    merger.append(file)

merger.write("merged.pdf")
merger.close()
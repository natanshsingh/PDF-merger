from PyPDF2 import PdfMerger  # Use PdfMerger, not PdfWriter

merger = PdfMerger()

pdfs = []
n = int(input("Enter the number of PDF files to merge: \n"))

for i in range(n):
    name = input(f"Enter the name of PDF file {i + 1} (with .pdf extension): ")
    pdfs.append(name)

for pdf in pdfs:
    merger.append(pdf)

merger.write("merged-pdf.pdf")
merger.close()
print("PDF files merged successfully into 'merged-pdf.pdf'.")
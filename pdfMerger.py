from PyPDF2 import PdfWriter

merger = PdfWriter()




merger = PdfWriter()
filesInput = input("Enter PDFs to merge (comma-separated) : ").split(",")
print("Merging PDF files...")
print(filesInput)
for pdf in filesInput : 
    merger.append(pdf)
merger.write("merged-pdf.pdf")
merger.close()
print("PDF files merged and saved as merged.pdf")
from weasyprint import HTML

HTML("templates/invoice_original.html").write_pdf("output/local_invoice_original.pdf")

print("PDF created successfully!")
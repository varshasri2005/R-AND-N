$word = New-Object -ComObject Word.Application
$doc = $word.Documents.Open('C:\Users\DELL\OneDrive\Desktop\R and D\Final_IEEE_Paper_V12.docx')
$doc.SaveAs([ref] 'C:\Users\DELL\OneDrive\Desktop\R and D\Final_IEEE_Paper_V12.pdf', [ref] 17)
$doc.Close()
$word.Quit()

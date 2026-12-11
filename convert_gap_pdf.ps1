$word = New-Object -ComObject Word.Application
$doc = $word.Documents.Open('c:\Users\DELL\OneDrive\Desktop\R and D\Research_Gap_Analysis.docx')
$doc.SaveAs([ref] 'c:\Users\DELL\OneDrive\Desktop\R and D\Research_Gap_Analysis.pdf', [ref] 17)
$doc.Close()
$word.Quit()

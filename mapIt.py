import requests , bs4
url='https://autbor.com/breadcrumbs/'
page='index.html'
while True:
  res=requests.get(url + page)
  res.raise_for_status()
  soup=bs4.BeautifulSoup(res.text, 'html.parser')
  page_text=soup.select('#hello').getText()
  print(str(page_text))
  if 'Go to' in page_text:
   page = page_text[len('Go to '):]
   print(f'Next page is {page}')
  else:
   print(page_text)
   break # 





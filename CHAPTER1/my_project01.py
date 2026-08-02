import urllib.request
url_file = urllib.request.urlopen('http://data.pr4e.org/cover3.jpg')
output_file = open('cover3.jpg','wb')
total_size = 0
while True:
    chunk = url_file.read(100000)
    if len(chunk) < 1 :
     break
    total_size = total_size + len(chunk)
    output_file.write(chunk)
print(total_size)
url_file.close()
output_file.close()

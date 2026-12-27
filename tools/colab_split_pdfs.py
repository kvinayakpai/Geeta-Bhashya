# Split the Geeta Bhashya volumes in Google Drive into parts under 9 MB.
# Run in Google Colab (colab.research.google.com > New notebook), paste this
# into one cell and press Run. It asks once for access to your Drive, then
# writes "GEETA BHASHYA VOL-2 part 1.pdf" and so on next to the originals.
# The originals are not changed.
!pip -q install pypdf
import io, os, math
from google.colab import drive
from pypdf import PdfReader, PdfWriter

drive.mount('/content/drive')
FOLDER = '/content/drive/MyDrive/Bhagavadgita '   # the folder name ends with a space
if not os.path.isdir(FOLDER):
    FOLDER = '/content/drive/MyDrive/Bhagavadgita'
LIMIT = 9 * 1024 * 1024

def size_of(reader, a, b):
    w = PdfWriter()
    for i in range(a, b):
        w.add_page(reader.pages[i])
    buf = io.BytesIO(); w.write(buf)
    return buf.getvalue()

for vol in ['GEETA BHASHYA VOL-2.pdf', 'GEETA BHASHYA VOL-3.pdf', 'GEETA BHASHYA VOL-4.pdf']:
    src = os.path.join(FOLDER, vol)
    r = PdfReader(src)
    n = len(r.pages)
    per = max(1, int(n * LIMIT / os.path.getsize(src) * 0.9))
    start, part = 0, 1
    while start < n:
        end = min(n, start + per)
        data = size_of(r, start, end)
        while len(data) > LIMIT and end - start > 1:
            end = start + (end - start) // 2
            data = size_of(r, start, end)
        out = os.path.join(FOLDER, vol.replace('.pdf', f' part {part}.pdf'))
        open(out, 'wb').write(data)
        print(out, f'pages {start + 1}-{end}', f'{len(data) / 1e6:.1f} MB')
        start, part = end, part + 1
print('Done')

from PIL import Image
import sys,os

# im = Image.open('img.png')
# print(im.format,im.size,im.mode)

# im.show()

for infile in sys.argv[1:]:
  f, e = os.path.splitext(infile)
  outfile = f + '.jpg'
  if infile != outfile:
    try:
      with Image.open(infile) as im:
        im.save(outfile)
    except OSError:
      print('cannot covert', infile)
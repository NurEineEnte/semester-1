from filters import blur
import image
import sys
if len(sys.argv) < 3:
    print("please supply two file names on command line")
else:
    myimage = image.Image()
    myimage.create_pixels(24, 7, )
    path = "../../images/" + sys.argv[1]
    myimage.read_pgm(path)

    blur(myimage)
    myimage.write_pgm(sys.argv[2])

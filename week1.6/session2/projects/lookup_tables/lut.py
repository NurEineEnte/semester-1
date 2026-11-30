import image
myimage = image.Image()
myimage.create_pixels(24, 7, )
myimage.read_pgm(r"..\..\images\coins.pgm")
myimage.write_pgm("coins.pgm")
print(myimage.pixels)

lut = []
for i in myimage.pixels:
    contrastvaluetoadd = i - myimage.max_value/2
    contrastvaluetoadd = int(round((0.5 * contrastvaluetoadd), 0))
    lut.append(contrastvaluetoadd)
for g in range(myimage.height*myimage.width):
    i = myimage.pixels[g]
    i += lut[i]
    if i > 255:
        i == 255
    elif i < 0:
        i = 0
    myimage.__setitem__(g, i)
myimage.write_pgm("lookuptable.pgm")

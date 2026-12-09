import image


def blur(myimage):
    matrix = [[1,1,1],[1,1,1],[1,1,1]]
    for row in range(1, myimage.height - 1):
        for col in range(1, myimage.width - 1):
            total = 0
            total += myimage.get(row-1,col-1) * matrix[0][0]
            total += myimage.get(row-1,col) * matrix[0][1]
            total += myimage.get(row-1,col+1) * matrix[0][2]
            total += myimage.get(row,col-1) * matrix[1][0]
            total += myimage.get(row,col) * matrix[1][1]
            total += myimage.get(row,col+1) * matrix[1][2]
            total += myimage.get(row+1,col-1) * matrix[2][0]
            total += myimage.get(row+1,col) * matrix[2][1]
            total += myimage.get(row+1,col+1) * matrix[2][2]
                    
        
            
            meanpixel = total//9
            myimage.set(row,col, meanpixel)

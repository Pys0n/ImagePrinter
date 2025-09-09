from PIL import Image
from sys import argv

def print_image(imagefile: str, size: tuple[int] = None):
    '''
    Prints the image in `imagefile` to the terminal.

    `size` needs to be a tuple or list with the content `(width, height)`.
    '''

    image = Image.open(imagefile)       # open image file
    if size != None:                    # if user selects the size:
        image = image.resize(size)      # resize the image

    w, h = image.size                   # set width and height variables

    for y in range(h):                  # go through every pixel   
        for x in range(w):
            try:                                        
                r, g, b, a = image.getpixel((x, y))             # get pixel color (and alpha)
            except:
                r, g, b = image.getpixel((x, y))                # get pixel color

            print(f"\033[48;2;{r};{g};{b}m  \033[0m", end='')   # print pixel to the terminal (2:1)

        print()                         # line break after pixel row


if __name__ == '__main__':
    if len(argv) == 2:
        print_image(argv[1])
    elif len(argv) == 4:
        print_image(argv[1], (int(argv[2]), int(argv[3])))
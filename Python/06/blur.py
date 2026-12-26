from PIL import Image, ImageFilter

before = Image.open("bridge.bmp") # Open the image file

after = before.filter(ImageFilter.BoxBlur(10)) # Apply the blur filter to the image

after.save("out.bmp") # Save the blurred image to a new file

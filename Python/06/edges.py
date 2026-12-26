from PIL import Image, ImageFilter
before = Image.open("bridge.bmp") # Open the image file
after = before.filter(ImageFilter.FIND_EDGES) # Apply the edge detection filter to the image
after.save("out.bmp") # Save the edge-detected image to a new file

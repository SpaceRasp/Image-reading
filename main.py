import cv2

# There are 3 parameters to read an image - 
#cv2.IMREAD_COLOR (1) => Specify to load the image in color
#cv2.IMREAD_GRAYSCALE (0) => Specify to load the image in grayscale / black & white
#cv2.IMREAD_UNCHANGED (-1) => Specify to load the image unchanged.
#imshow function - load the image in the new window basically showing the image

img = cv2.imread("C:/Users/avane/Documents/Image/lesson 1/forest.jpg", cv2.IMREAD_GRAYSCALE)

cv2.imshow("first project", img)

cv2.waitKey(0)
cv2.destroyAllWindows()
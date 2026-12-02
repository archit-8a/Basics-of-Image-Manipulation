
import cv2
import matplotlib.pyplot as plt

image= cv2.imread("AiStudioCode/Computer Vision/SportCar.jpg")


#Convert BGR to RGB
image_rgb=cv2.cvtColor(image,cv2.COLOR_BGR2HLS)
plt.imshow(image_rgb)
plt.title("RGB Image")
plt.show()
cv2.waitKey()

#

image_gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
plt.imshow(image_gray)
plt.title("RGB Image")
plt.show()
cv2.waitKey()

resized_image= cv2.resize(image_gray, (500,400))
plt.imshow(image_gray)
plt.title("RGB Image")
plt.show()
cv2.waitKey()


















import cv2 

image=cv2.imread("AiStudioCode/Computer Vision/Pokemon.jpg")

#Convert BGR to RGB



image_rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
cv2.imshow("Loaded Image",image_rgb)

cv2.waitKey(0)
#Covert to grayscale
gray_image= cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
cv2.imshow("Loaded Image",gray_image)
cv2.waitKey(0)

#Cropping the Image
cropped_image=image[100:300,200:400]
cropper_rgb=cv2.cvtColor(cropped_image,cv2.COLOR_BGR2RGB)
cv2.imshow("Cropped Image",cropper_rgb)
cv2.waitKey(0)


"""cv2.destroyAllWindows()     #To close the window"""



#Second Part (To add more color types)
#Convert BGR to RGB



image_rgb1=cv2.cvtColor(image,cv2.COLOR_BGR2HLS)
cv2.imshow("Loaded Image",image_rgb1)

cv2.waitKey(0)
#Covert to grayscale
gray_image1= cv2.cvtColor(image,cv2.COLOR_BGR2YUV_UYVY)
cv2.imshow("Loaded Image",gray_image1)
cv2.waitKey(0)

#Cropping the Image
cropped_image1=image[100:300,200:400]
cropper_rgb1=cv2.cvtColor(cropped_image1,cv2.COLOR_BGR2RGB)
cv2.imshow("Cropped Image",cropper_rgb1)
cv2.waitKey(0)


cv2.destroyAllWindows()     #To close the window















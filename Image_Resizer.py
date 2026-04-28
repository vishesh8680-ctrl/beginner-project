import cv2
scale_percent = 50
image_path = r"C:\Users\VISHESH\OneDrive\Desktop\Vishesh\Vishesh.jpg"

destination = "new_image.png"
image = cv2.imread(image_path, cv2.IMREAD_UNCHANGED)

# cv2.imshow("Title", image)
new_width = int(image.shape[1] * scale_percent / 100)
new_height = int(image.shape[0] * scale_percent / 100)

dsize = (new_width,new_height)
output = cv2.resize(image,dsize)
cv2.imwrite(destination,output)
cv2.imshow("Resized Image",output)
cv2.waitKey(0)
cv2.destroyAllWindows()
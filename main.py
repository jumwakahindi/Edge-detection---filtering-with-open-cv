import cv2 #image processing
import numpy as np #numerical operations
import matplotlib.pyplot as plt #display the image
#function-display the image
def display_image(title,image):
    plt.figure(figsize=(9,9))
    #check if image is in grayscale
    if len(image.shape)==2:
        plt.imshow(image,cmap='gray')
    else:
        #colored image
        plt.imshow(cv2.cvtColor(cv2.COLOR_BGR2RGB))
    plt.title(title)
    plt.show()        
#main function
def edge_detection(image_path):
    #load the image
    image=cv2.imread(image_path)
    #check if tge image exists
    if image is None:
        print("Image not found")
        return
    #convert to grayscale
    gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    display_image("Grayscale Image", gray_image)
    #show menu
    print("1.Gaisian Blur")
    print("2.Sobel Edge detection")
    print("3.Median Filter")
    print("4.Canny Edge detection")
    print("5.Laplacian Edge detection")
    print("6. Exit")
    #loop-stop when user enters option 6
    while True:
        choice=int(input("Enter your choice:"))
        if choice==6:
            print("Exiting")
            break
        elif choice==2:
            sx=cv2.Sobel(gray_image,cv2.CV_64F,1,0) #starting point
            sy=cv2.Sobel(gray_image,cv2.CV_64F,0,1) #ending point
            result=cv2.bitwise_or(sx.astype(np.uint8),sy.astype(np.uint8))
            display_image("Sobel Edge detection",result)
        elif choice==4:
            #set edge intensity
            t1=int(input("Lower threshold"))
            t2=int(input("Upper threshold"))
            display_image("Canny Edge detection", cv2.Canny(gray_image, t1, t2))
        elif choice==5:
            lap=cv2.Laplacian(gray_image,cv2.CV_64)
            display_image("Lasplacian Edge detection", lap)
        elif choice==1:
            #blur strength
            k=int(input("Enter the blur strength(must be odd):")) 
            display_image("Gaussian Blur",cv2.GaussisnBlur(image,(k,k),0))   
        elif choice==3:
            k=int(input("Enter the blur strength(must be odd):"))
            display_image("Median Filter",cv2.medianBlur(image,k))  
#run the code
edge_detection("image.png")                      
    

import cv2

cap=cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error:Cannot open camera")
    exit()
print("Press SPACE to capture image...")

while True:
    ret,frame =cap.read()
    if not ret:
        print("Failed to grab frame")
        break
    # Show the camera feed
    cv2.imshow("Camera",frame)
    key=cv2.waitKey(1)
    if key%256==32 :
        img_name="c:\\Users\\PRAJNA\\Downloads\\sample.jpg"
        cv2.imwrite(img_name,frame)
        print(f"Image captured and saved as {img_name}")
        break
    elif key%256==27: # ESC pressed
        print("Escape hit, closing...")
        break
cap.release()
cv2.destroyAllWindows()

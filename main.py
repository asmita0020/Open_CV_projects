                                                              # Pink Color detection 
import cv2
from util import get_limits

# bgr values
pink = [137, 118, 163]

# Open webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        break

   
    hsvImage = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

  
    lowerLimit, upperLimit = get_limits(pink)

  
    mask = cv2.inRange(hsvImage, lowerLimit, upperLimit)

    # Find contours
    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # Draw rectangle around large yellow objects
    for cnt in contours:
        area = cv2.contourArea(cnt)

        if area > 1000:      # Increase if small objects are detected
            x, y, w, h = cv2.boundingRect(cnt)
            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                5
            )

    
    cv2.imshow("frame", frame)
    

    # Press q to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

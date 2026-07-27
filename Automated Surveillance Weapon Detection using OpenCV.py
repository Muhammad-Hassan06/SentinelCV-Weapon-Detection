import cv2
import imutils

# Load the cascade classifier
gun_cascade = cv2.CascadeClassifier("cascade.xml")
camera = cv2.VideoCapture(0)

print("Starting camera... Press 'q' to quit.")

while True:
    ret, frame = camera.read()
    if not ret:
        break

    # Resize and convert to grayscale
    frame = imutils.resize(frame, width=500)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # STRICTER DETECTION: Increased minNeighbors from 5 to 20 to stop false positives!
    # If it's STILL detecting random things, change 20 to 25 or 30.
    # If it stops detecting your test gun entirely, drop it down to 12 or 15.
    guns = gun_cascade.detectMultiScale(
        gray, scaleFactor=1.3, minNeighbors=20, minSize=(100, 100)
    )

    # If a gun is found, draw boxes and live warnings
    if len(guns) > 0:
        print("⚠️ ALERT: Weapon detected in frame!")  # Prints live in terminal

        for x, y, w, h in guns:
            # Draw a thicker red box instead of blue
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 3)

            # Add text overlay directly above the bounding box
            cv2.putText(
                frame,
                "WEAPON DETECTED",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 0, 255),
                2,
            )

    # Show the live video feed
    cv2.imshow("Security Feed - Press q to quit", frame)

    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
print("Camera turned off.")
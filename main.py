import cv2
import os
import time

XML_FILE = "plate_number.xml"
VIDEO_FILE = "video/car.mp4"

# Check files
if not os.path.exists(XML_FILE) or not os.path.exists(VIDEO_FILE):
     print("XML or video file not found!")
     exit()

# Load detector
detector = cv2.CascadeClassifier(XML_FILE)

if detector.empty():
    print("Cannot load XML!")
    exit()

# Open video
cap = cv2.VideoCapture(VIDEO_FILE)

if not cap.isOpened():
    print("Cannot open video!")
    exit()

paused = False
waiting = False
no_plate = 0
count = 0
RESET_FRAMES = 10

while True:

    # Read frame
    if not paused:
        success, frame = cap.read()

        if not success:
            print("Video finished!")
            break

    # Copy frame
    result = frame.copy()

    # Detect plate
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    plates = detector.detectMultiScale(gray,
        1.1,
        5,
        minSize=(30, 15)
    )

    # Detection logic
    if not paused:

        if len(plates) > 0 and not waiting:
            count += 1
            print(f"Plate detected #{count}")

            paused = True
            waiting = True
            no_plate = 0

        elif len(plates) == 0 and waiting:
            no_plate += 1

            if no_plate >= RESET_FRAMES:
                waiting = False
                no_plate = 0
                print("Ready for next plate!")

    # Draw plate
    for x, y, w, h in plates:

        cv2.rectangle(
            result,
            (x, y),
            (x + w, y + h),
            (255, 0, 0),
            3
        )

        plate = frame[y:y+h, x:x+w]

        if plate.size:
            enlarged = cv2.resize(plate, (500, 200))

            if enlarged.shape[0] <= result.shape[0] and \
               enlarged.shape[1] <= result.shape[1]:

                result[10:210, 10:510] = enlarged

        break

    # Status
    status = "STOPPED - PLATE DETECTED" if paused else "PLAYING"

    cv2.putText(
        result,
        status,
        (20, result.shape[0] - 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255) if paused else (0, 255, 0),
        2
    )

    cv2.putText(
        result,
        f"Detected: {count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        2
    )

    if paused:
        cv2.putText(
            result,
            "Press C to continue",
            (20, result.shape[0] - 15),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

    # Show
    cv2.imshow("License Plate Detection", result)

    # Keyboard
    key = cv2.waitKey(30) & 0xFF

    if key == ord("q"):
        break

    if key == ord("c") and paused:
        paused = False

cap.release()
cv2.destroyAllWindows()

print(f"Total plates detected: {count}")
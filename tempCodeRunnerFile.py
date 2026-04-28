import cv2
import csv
from datetime import datetime
from deepface import DeepFace

video_capture = cv2.VideoCapture(0)

if not video_capture.isOpened():
    print("Error: Camera not working")
    exit()

# Known images
known_faces = {
    "Vishesh": "faces/Vishesh.jpg",
    "Rohan": "faces/rohan.jpg"
}

students = list(known_faces.keys())

now = datetime.now()
current_date = now.strftime("%Y-%m-%d")

f = open(f"{current_date}.csv", "w+", newline="")
lnwriter = csv.writer(f)

while True:
    ret, frame = video_capture.read()
    if not ret:
        print("Failed to grab frame")
        break

    name = "Unknown"

    # Save temporary frame
    temp_img_path = "temp.jpg"
    cv2.imwrite(temp_img_path, frame)

    # Compare with known faces
    for person_name, img_path in known_faces.items():
        try:
            result = DeepFace.verify(temp_img_path, img_path, enforce_detection=False)

            if result["verified"]:
                name = person_name
                break
        except:
            pass

    # Mark attendance
    if name != "Unknown":
        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")

        if name in students:
            students.remove(name)
            lnwriter.writerow([name, current_time])

    # Display
    cv2.putText(frame, name + " Present", (10, 100),
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)

    cv2.imshow("Attendance", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

video_capture.release()
cv2.destroyAllWindows()
f.close()
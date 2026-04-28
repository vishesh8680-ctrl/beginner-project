import cv2
import torch
import numpy as np
import os
from facenet_pytorch import MTCNN, InceptionResnetV1

# Initialize models
device = 'cuda' if torch.cuda.is_available() else 'cpu'
mtcnn = MTCNN(keep_all=True, device=device)
resnet = InceptionResnetV1(pretrained='vggface2').eval().to(device)

# Load known faces
known_embeddings = []
known_names = []

dataset_path = "faces"

for person_name in os.listdir(dataset_path):
    person_path = os.path.join(dataset_path, person_name)

    for image_name in os.listdir(person_path):
        img_path = os.path.join(person_path, image_name)

        img = cv2.imread(img_path)
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        face = mtcnn(img_rgb)

        if face is not None:
            embedding = resnet(face.unsqueeze(0).to(device))
            known_embeddings.append(embedding.detach().cpu())
            known_names.append(person_name)

print("Training complete!")

# Start webcam
cap = cv2.VideoCapture(0)

def get_name(face_embedding):
    min_dist = float("inf")
    name = "Unknown"

    for i, known_embedding in enumerate(known_embeddings):
        dist = torch.norm(face_embedding - known_embedding).item()

        if dist < min_dist:
            min_dist = dist
            name = known_names[i]

    # Threshold (tune this for accuracy)
    if min_dist > 0.9:
        return "Unknown"
    return name

while True:
    ret, frame = cap.read()
    if not ret:
        break

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    boxes, _ = mtcnn.detect(rgb_frame)

    if boxes is not None:
        faces = mtcnn(rgb_frame)

        for i, box in enumerate(boxes):
            if faces is None:
                continue

            face_embedding = resnet(faces[i].unsqueeze(0).to(device))
            name = get_name(face_embedding.detach().cpu())

            x1, y1, x2, y2 = map(int, box)

            # Draw box
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

            # Show name
            cv2.putText(frame, name, (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 1,
                        (0, 255, 0), 2)

    cv2.imshow("High Accuracy Face Recognition", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
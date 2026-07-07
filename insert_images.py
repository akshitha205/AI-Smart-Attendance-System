import os
from db import connection, cursor

IMAGE_FOLDER = "dataset/2023 Batch Photos"

for file in os.listdir(IMAGE_FOLDER):

    if file.endswith(".jpg") or file.endswith(".png") or file.endswith(".jpeg"):

        usn = os.path.splitext(file)[0]

        image_path = os.path.join(IMAGE_FOLDER, file)

        cursor.execute("""
            INSERT INTO student_images(usn, image_path)
            VALUES(%s,%s)
            ON DUPLICATE KEY UPDATE
            image_path=%s
        """, (usn, image_path, image_path))

connection.commit()

print("All images inserted successfully!")

cursor.close()
connection.close()
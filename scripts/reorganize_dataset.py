import os
import shutil

source_folder = "../dataset/videos"

for file in os.listdir(source_folder):

    if file.endswith(".mp4"):

        class_id = file.split("_")[0]

        class_folder = os.path.join(source_folder, class_id)

        os.makedirs(class_folder, exist_ok=True)

        src = os.path.join(source_folder, file)
        dst = os.path.join(class_folder, file)

        shutil.move(src, dst)

print("Dataset reorganized successfully!")
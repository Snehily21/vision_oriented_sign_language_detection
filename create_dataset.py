import os
import numpy as np

DATASET_PATH = "dataset"

X = []
y = []
labels = []

# dataset folders read karo
for label_index, label_name in enumerate(os.listdir(DATASET_PATH)):

    label_path = os.path.join(DATASET_PATH, label_name)

    if not os.path.isdir(label_path):
        continue

    labels.append(label_name)

    for file in os.listdir(label_path):

        if file.endswith(".npy"):

            file_path = os.path.join(label_path, file)

            data = np.load(file_path)

            X.append(data)
            y.append(label_index)

# numpy array convert
X = np.array(X)
y = np.array(y)

print("X shape:", X.shape)
print("y shape:", y.shape)

# save dataset
np.save("X.npy", X)
np.save("y.npy", y)

# save labels
with open("labels.txt", "w") as f:
    for label in labels:
        f.write(label + "\n")

print("Dataset saved successfully!")
print("Detected labels:", labels)
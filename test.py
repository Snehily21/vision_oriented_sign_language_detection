import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from tensorflow.keras.utils import to_categorical
from sklearn.model_selection import train_test_split
from tensorflow.keras.callbacks import EarlyStopping

# ===== Load dataset =====

X = np.load("X.npy")
y = np.load("y.npy")

print("X shape:", X.shape)
print("y shape:", y.shape)

# ===== number of classes =====

num_classes = len(np.unique(y))
print("Total classes:", num_classes)

# ===== One hot encoding =====

y = to_categorical(y, num_classes)

# ===== Train test split =====

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ===== Model =====

model = Sequential()

model.add(LSTM(64, return_sequences=True, input_shape=(30,63)))
model.add(Dropout(0.2))

model.add(LSTM(128))
model.add(Dropout(0.2))

model.add(Dense(64, activation="relu"))
model.add(Dense(num_classes, activation="softmax"))

# ===== Compile =====

model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()

# ===== Early stopping =====

early_stop = EarlyStopping(
    monitor="val_loss",
    patience=10,
    restore_best_weights=True
)

# ===== Training =====

history = model.fit(
    X_train,
    y_train,
    validation_data=(X_test, y_test),
    epochs=80,
    batch_size=16,
    callbacks=[early_stop]
)

# ===== Save model =====

model.save("sign_language_model.h5")

print("Training complete!")
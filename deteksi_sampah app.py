import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense
import os

# Dataset Folder Structure:
data_dir = 'dataset'
img_size = (150, 150)
batch = 16

# Data augumentation / scaling
datagen = ImageDataGenerator(rescale=1./255, validation_split=0.2)

train = datagen.flow_from_directory(
    data_dir,
    target_size=img_size,
    batch_size=batch,
    subset='training'
)

val = datagen.flow_from_directory(
    data_dir,
    target_size=img_size,
    batch_size=batch,
    subset='validation'
)

# CNN Model Sederhana
model = Sequential([
    Conv2D(32, (3,3), activation='relu', input_shape=(150,150,3)),
    MaxPooling2D(),
    Conv2D(64, (3,3), activation='relu'),
    MaxPooling2D(),
    Flatten(),
    Dense(64, activation='relu'),
    Dense(1, activation='sigmoid')  # Binary: Organik vs Anorganik
])

model.compile(optimizer='adam',
              loss='binary_crossentropy',
              metrics=['accuracy'])

model.fit(train, validation_data=val, epochs=10)

# Save model
os.makedirs('model', exist_ok=True)
model.save("model/model_sampah.h5")

print("Model tersimpan!")

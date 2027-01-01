from sklearn.model_selection import train_test_split
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.optimizers import SGD
import matplotlib.pyplot as plt
import pandas as pd

data = pd.read_csv('dataset.csv')
X = data[['x', 'y', 'phi']]
y = data[['theta1', 'theta2', 'theta3']]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = Sequential([
    Dense(50, activation='relu', input_shape=(3,)),
    Dense(50, activation='relu'),
    Dense(3, activation='linear')
])

model.compile(optimizer=SGD(learning_rate=0.01), loss='mse')
history = model.fit(X_train, y_train, epochs=200, validation_split=0.2)

loss = model.evaluate(X_test, y_test)
print(f'Test loss: {loss}')

plt.plot(history.history['loss'], label='Train Loss')
plt.plot(history.history['val_loss'], label='Validation Loss')
plt.legend()
plt.xlabel('Epochs')
plt.ylabel('Loss')
plt.show()

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

def build_lstm_model():

    model = Sequential()

    model.add(
        LSTM(
            32,
            input_shape=(1,2)
        )
    )

    model.add(Dense(16, activation='relu'))

    model.add(Dense(1, activation='sigmoid'))

    model.compile(
        optimizer='adam',
        loss='binary_crossentropy',
        metrics=['accuracy']
    )

    return model

def load_lstm_model():

    model = build_lstm_model()

    model.load_weights("ids_model.weights.h5")

    return model
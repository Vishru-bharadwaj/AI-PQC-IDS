from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, Dense

def build_autoencoder():

    inp = Input(shape=(2,))

    encoded = Dense(4, activation='relu')(inp)

    decoded = Dense(2)(encoded)

    model = Model(inp, decoded)

    model.compile(
        optimizer='adam',
        loss='mse'
    )

    return model

def load_autoencoder():

    model = build_autoencoder()

    model.load_weights("autoencoder.weights.h5")

    return model
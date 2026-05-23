import tensorflow as tf


def carregar_dados():
    """Carrega e normaliza o dataset CIFAR-10."""
    (x_train, y_train), (x_test, y_test) = tf.keras.datasets.cifar10.load_data()

    x_train = x_train.astype("float32") / 255.0
    x_test = x_test.astype("float32") / 255.0

    return (x_train, y_train), (x_test, y_test)


def criar_modelo():
    """Cria uma CNN simples para reconhecer as 10 classes do CIFAR-10."""
    modelo = tf.keras.models.Sequential(
        [
            tf.keras.layers.Input(shape=(32, 32, 3)),
            tf.keras.layers.Conv2D(32, (3, 3), activation="relu"),
            tf.keras.layers.MaxPooling2D((2, 2)),
            tf.keras.layers.Conv2D(64, (3, 3), activation="relu"),
            tf.keras.layers.MaxPooling2D((2, 2)),
            tf.keras.layers.Conv2D(64, (3, 3), activation="relu"),
            tf.keras.layers.Flatten(),
            tf.keras.layers.Dense(64, activation="relu"),
            tf.keras.layers.Dense(10, activation="softmax"),
        ]
    )

    modelo.compile(
        optimizer="adam",
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )

    return modelo


def main():
    (x_train, y_train), (x_test, y_test) = carregar_dados()
    modelo = criar_modelo()

    modelo.summary()

    modelo.fit(
        x_train,
        y_train,
        epochs=10,
        validation_data=(x_test, y_test),
    )

    perda, acuracia = modelo.evaluate(x_test, y_test, verbose=2)
    print(f"Acuracia no teste: {acuracia:.4f}")
    print(f"Perda no teste: {perda:.4f}")

    modelo.save("modelo_cifar10.h5")
    print("Modelo salvo como modelo_cifar10.h5")


if __name__ == "__main__":
    main()

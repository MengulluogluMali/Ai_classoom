import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder 
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
import matplotlib.pyplot as plt

data = pd.read_csv("train.csv")


#Sınıf sayısının belirlenmesi
le = LabelEncoder().fit(data.price_range)
labels = le.transform(data.price_range)
classes = list(le.classes_)

#orijinal'''
'''
x = data.drop(["price_range"], axis = 1)
'''
x = data.drop(["blue," "fc", "int_memory", "ram", "wifi"], axis = 1)
y = labels

#Yeni



#Veri standartlaştırılması
sc = StandardScaler()
x= sc.fit_transform(x)
'''
#eğitim ve test verilerinin hazırlanması
x_train, x_test, y_train, y_test = train_test_split(x,y, test_size=0.3)

#Çıktı değerlerini kategorize etme

y_train = to_categorical(y_train)
y_test = to_categorical(y_test)

# YSA modeli
#kendi modelim bi dense katmanı daha ekledim

model = Sequential()
model.add(Dense(16, input_dim = 20, activation = "relu"))
model.add(Dense(12, activation = "relu"))
model.add(Dense(12, activation = "relu"))
model.add(Dense(4,activation = "softmax"))
model.summary()

#modelin derlenmesi
model.compile(loss = "categorical_crossentropy", optimizer = "adam", metrics = ["accuracy"])

#modelin eğitilmesi

model.fit(x_train,y_train, validation_data=(x_test,y_test), epochs=20)

print("AVG train loss:", np.mean(model.history.history["loss"]))
print("AVG train accuracy:", np.mean(model.history.history["accuracy"]))
print("AVG validation loss:", np.mean(model.history.history["val_loss"]))
print("AVG validation accuracy:", np.mean(model.history.history["val_accuracy"]))

plt.plot(model.history.history["accuracy"])
plt.plot(model.history.history["val_accuracy"])
plt.title("Model Accuracy")
plt.ylabel("Accuracy")
plt.xlabel("Epoch")
plt.legend(["Treining","Test"], loc="upper left")
plt.show(block = True)

plt.plot(model.history.history["loss"])
plt.plot(model.history.history["val_loss"])
plt.title("Model Loss")
plt.ylabel("Loss")
plt.xlabel("Epoch")
plt.legend(["Treining","Test"], loc="upper left")
plt.show(block = True)
'''

from sklearn.model_selection import KFold

kfold = KFold(n_splits=5, shuffle=True, random_state=42)

acc_scores = []

for train_index, test_index in kfold.split(x):

    x_train, x_test = x[train_index], x[test_index]
    y_train, y_test = y[train_index], y[test_index]

    y_train = to_categorical(y_train)
    y_test = to_categorical(y_test)

    # Model her fold’da yeniden oluşturulmalı
    model = Sequential()
    model.add(Dense(16, input_dim=20, activation="relu"))
    model.add(Dense(12, activation="relu"))
    model.add(Dense(12, activation="relu"))
    model.add(Dense(4, activation="softmax"))

    model.compile(loss="categorical_crossentropy",
                  optimizer="adam",
                  metrics=["accuracy"])

    model.fit(x_train, y_train, epochs=20, verbose=0)

    loss, acc = model.evaluate(x_test, y_test, verbose=0)
    acc_scores.append(acc)

print("Fold Accuracies:", acc_scores)
print("Mean Accuracy:", np.mean(acc_scores))
print("Std Accuracy:", np.std(acc_scores))


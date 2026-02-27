import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder 
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve, auc
data = pd.read_csv("diabetes.csv")


#Sınıf sayısının belirlenmesi
le = LabelEncoder().fit(data.Outcome)
labels = le.transform(data.Outcome)
classes = list(le.classes_)


x = data.drop(["Outcome"], axis = 1)

y = labels

#Yeni



#Veri standartlaştırılması
sc = StandardScaler()
x= sc.fit_transform(x)


#eğitim ve test verilerinin hazırlanması
x_train, x_test, y_train, y_test = train_test_split(x,y, test_size=0.3)

#Çıktı değerlerini kategorize etme

y_train = to_categorical(y_train)
y_test = to_categorical(y_test)

# YSA modeli
#kendi modelim bi dense katmanı daha ekledim

model = Sequential()
model.add(Dense(16, input_dim = 8, activation = "relu"))
model.add(Dense(12, activation = "relu"))
model.add(Dense(12, activation = "relu"))
model.add(Dense(2,activation = "softmax"))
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



# Modelden tahmin olasılıkları
y_pred_prob = model.predict(x_test)  # shape: (n_samples, 2)

# Y_test zaten one-hot encoded, sadece sınıf 1'i alabiliriz
# Binary classification için ROC için:
fpr, tpr, thresholds = roc_curve(y_test[:,1], y_pred_prob[:,1])
roc_auc = auc(fpr, tpr)

# Grafiği çiz
plt.figure(figsize=(6,6))
plt.plot(fpr, tpr, color='blue', lw=2, label=f'ROC curve (AUC = {roc_auc:.3f})')
plt.plot([0,1], [0,1], color='gray', linestyle='--')  # Rastgele tahmin çizgisi
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("ROC Curve - Diabetes Model")
plt.legend(loc="lower right")
plt.grid(True)
plt.show()

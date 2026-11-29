import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from tensorflow.keras import layers, models, optimizers, Sequential
from sklearn.metrics import accuracy_score
from tensorflow.keras.utils import to_categorical
from sklearn.preprocessing import LabelEncoder
from keras import optimizers # 导入优化器
from keras.regularizers import l2
from tensorflow.keras.layers import Dense, Conv1D, Input, Reshape, Permute, Add, Flatten, BatchNormalization, Activation, Dropout
import matplotlib.pyplot as plt

#  忽略弹出的warnings
import warnings
warnings.filterwarnings('ignore')

#加载数据集，并查看数据结构
df = pd.read_csv('X_data_bin_diff_9.csv', header = None)  #读取无标题行，需要加header = None
print(type(df))


#X = df.iloc[:,0:128].values  #读取特征列
#y = df.iloc[:,128].values    #读取标签列

#X = df.iloc[:,0:192].values  #读取特征列
#y = df.iloc[:,192].values    #读取标签列

X = df.iloc[:,0:384].values  #读取特征列
y = df.iloc[:,384].values    #读取标签列

#print(X)
print(len(X))
#print(len(X[0]))
#print(y)

'''
label_encoder = LabelEncoder()
y = label_encoder.fit_transform(y)
y = to_categorical(y, 2) # 将标签转换为One-hot编码，第二项常量代表分类数目
'''
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.2,stratify = y)

print(len(X_train))
print(X.shape)

train_size = int(X_train.shape[0])
test_size = int(X_test.shape[0])


#X_train = X_train.reshape((train_size, 16, 8))
#X_test = X_test.reshape((test_size, 16, 8))

#X_train = X_train.reshape((train_size, 32, 4))
#X_test = X_test.reshape((test_size, 32, 4))

#X_train = X_train.reshape((train_size, 64, 2))
#X_test = X_test.reshape((test_size, 64, 2))

#X_train = X_train.reshape((train_size, 32, 6))
#X_test = X_test.reshape((test_size, 32, 6))

#X_train = X_train.reshape((train_size, 64, 3))
#X_test = X_test.reshape((test_size, 64, 3))

X_train = X_train.reshape((train_size, 32, 12))
X_test = X_test.reshape((test_size, 32, 12))

#X_train = X_train.reshape((train_size, 64, 6))
#X_test = X_test.reshape((test_size, 64, 6))
print(X_train.shape)

#构建CNN卷积网络
def create_model_cnn():
    #inp = Input(shape=(16, 8))
    #inp = Input(shape = (32,4))
    #inp = Input(shape=(64, 2))
    #inp = Input(shape=(32, 6))
    #inp = Input(shape=(64, 3))
    inp = Input(shape=(32, 12))
    #inp = Input(shape=(64, 6))
    conv0 = Conv1D(filters = 64, kernel_size = 1, padding = 'same', kernel_regularizer=l2(1e-4))(inp)
    conv0 = BatchNormalization()(conv0)
    conv0 = Activation('relu')(conv0)
    #conv0 = Dropout(0.5)(conv0)

    conv1 = conv0
    for i in range(5):
        conv1 = Conv1D(filters = 64, kernel_size = 3, padding = 'same', kernel_regularizer=l2(1e-4))(conv1)
        conv1 = BatchNormalization()(conv1)
        conv1 = Activation('relu')(conv1)
        #conv1 = Dropout(0.5)(conv1)

    flat1 = Flatten()(conv1)
    #flat1 = Dropout(0.5)(flat1)
    dense1 = Dense(128, kernel_regularizer=l2(1e-4))(flat1)
    dense1 = BatchNormalization()(dense1)
    dense1 = Activation('relu')(dense1)
    dense2 = Dense(128, kernel_regularizer=l2(1e-4))(dense1)
    dense2 = BatchNormalization()(dense2)
    dense2 = Activation('relu')(dense2)
    out = Dense(1, activation = 'sigmoid', kernel_regularizer=l2(1e-4))(dense2)
    model = models.Model(inputs = inp, outputs = out)
    return(model)

#构建残差神经网络
def create_model_Resnet():
    #inp = Input(shape=(16, 8))
    #inp = Input(shape = (32,4))
    #inp = Input(shape=(64, 2))
    #inp = Input(shape=(32, 6))
    #inp = Input(shape=(64, 3))
    inp = Input(shape=(32, 12))
    #inp = Input(shape=(64, 6))
    conv0 = Conv1D(filters = 64, kernel_size = 1, padding = 'same', kernel_regularizer=l2(1e-4))(inp)
    conv0 = BatchNormalization()(conv0)
    conv0 = Activation('relu')(conv0)

    shortcut = conv0
    for i in range(5):
        conv1 = Conv1D(filters = 64, kernel_size = 3, padding = 'same', kernel_regularizer=l2(1e-4))(shortcut)
        conv1 = BatchNormalization()(conv1)
        conv1 = Activation('relu')(conv1)
        conv2 = Conv1D(filters= 64, kernel_size=3, padding='same', kernel_regularizer=l2(1e-4))(conv1)
        conv2 = BatchNormalization()(conv2)
        conv2 = Activation('relu')(conv2)
        shortcut = Add()([shortcut, conv2])

    flat1 = Flatten()(shortcut)
    dense1 = Dense(128, kernel_regularizer=l2(1e-4))(flat1)
    dense1 = BatchNormalization()(dense1)
    dense1 = Activation('relu')(dense1)
    dense2 = Dense(128, kernel_regularizer=l2(1e-4))(dense1)
    dense2 = BatchNormalization()(dense2)
    dense2 = Activation('relu')(dense2)
    out = Dense(1, activation = 'sigmoid', kernel_regularizer=l2(1e-4))(dense2)
    model = models.Model(inputs = inp, outputs = out)
    return(model)

#cnn = create_model_cnn()
cnn = create_model_Resnet()
#cnn.compile(optimizer=optimizers.Adam(lr=1e -4), loss="mse", metrics=["accuracy"])
cnn.compile(optimizer=optimizers.Adam(lr=1e-4), loss='mse', metrics=['accuracy'])
history = cnn.fit(X_train, y_train, epochs=20, batch_size=5000, validation_data=(X_test, y_test))
test_loss, test_acc = cnn.evaluate(X_test, y_test)
print("Test accuracy: {:.2f}%".format(test_acc * 100))

# 显示训练过程中的学习曲线
def show_history(history):
    loss = history.history['loss']
    val_loss = history.history['val_loss']
    epochs = range(1, len(loss) + 1)
    plt.figure(figsize=(12, 4))
    plt.subplot(1, 2, 1)
    plt.plot(epochs, loss, 'bo', label='Training loss')
    plt.plot(epochs, val_loss, 'ro', label='Validation loss')
    plt.title('Training and validation loss')
    plt.xlabel('Epochs')
    plt.ylabel('Loss')
    plt.legend()
    acc = history.history['accuracy']
    val_acc = history.history['val_accuracy']
    plt.subplot(1, 2, 2)
    plt.plot(epochs, acc, 'bo', label='Training acc')
    plt.plot(epochs, val_acc, 'ro', label='Validation acc')
    plt.title('Training and validation accuracy')
    plt.xlabel('Epochs')
    plt.ylabel('Accuracy')
    plt.legend()
    plt.show()

show_history(history)
import numpy as np
import tensorflow as tf

def sigmoid(z) :
    return 1/(1+np.exp(-z))
# Importing the data of images

(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data(path='mnist.npz')
x_test = x_test/255
x_train = x_train/255

# Creating weights and biases

w1 = np.random.randn(784,128)* np.sqrt(2 / 784)
w2 = np.random.randn(128,64)* np.sqrt(2 / 128)
w3 = np.random.randn(64,10)* np.sqrt(2 / 64)
b1 = np.zeros((1,128))
b2 = np.zeros((1,64))
b3 = np.zeros((1,10))

# Reshaping the training data

m = x_train.shape[0]
X = x_train.reshape(m,-1)

# Back Propagation
for epoch in range(100) :

    # propagation
    z1 = X @ w1 + b1
    a1 = np.maximum(0,z1)
    z2 = a1 @ w2 + b2
    a2 = np.maximum(0,z2)
    z3 = a2 @ w3 + b3
    a3 = sigmoid(z3)

    lf = 1
    Y = np.eye(10)[y_train]

    dz3 = (a3*(1-a3)) * (1/m) * (a3-Y)
    dw3 = a2.T @ dz3
    db3 = np.sum(dz3, axis=0, keepdims=True)

    dz2 = (z2>0) * (dz3 @ w3.T)
    dw2 = a1.T @ dz2
    db2 = np.sum(dz2, axis=0, keepdims=True)    

    dz1 = (z1>0) * (dz2 @ w2.T)
    dw1 = X.T @ dz1
    db1 = np.sum(dz1, axis=0, keepdims=True)

    # Correcting the weights and biases
    w3 -= dw3*lf
    b3 -= db3*lf
    w2 -= dw2*lf
    b2 -= db2*lf
    w1 -= dw1*lf
    b1 -= db1*lf

    if epoch == 99 :
        total = 0
        for i,j in zip(a3,y_train) :
            if np.argmax(i) == j:
                total += 1

        accuracy = (total/60000)*100
        print(f"Accuracy (on training data) : {accuracy}")



m_test = x_test.shape[0]
X_test = x_test.reshape(m_test,-1)

 # propagation
z1 = X_test @ w1 + b1
a1 = np.maximum(0,z1)
z2 = a1 @ w2 + b2
a2 = np.maximum(0,z2)
z3 = a2 @ w3 + b3
a3 = sigmoid(z3)
total = 0
for i,j in zip(a3,y_test) :
    if np.argmax(i) == j:
        total += 1

accuracy = (total/m_test)*100
print(f"Accuracy (on test data): {accuracy}")
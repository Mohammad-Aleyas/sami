"""
SET 10 - Question 2:
Write a Python program to implement a simple Perceptron Learning Algorithm for the AND logic gate.
Display the weights after each iteration and test the trained model.
"""

def step(val):
    return 1 if val >= 0 else 0

def train_and_perceptron(lr=0.1, epochs=10):
    data = [
        ([0, 0], 0),
        ([0, 1], 0),
        ([1, 0], 0),
        ([1, 1], 1)
    ]
    w1, w2, bias = 0.0, 0.0, 0.0

    for epoch in range(1, epochs + 1):
        errors = 0
        for (x1, x2), target in data:
            net = w1 * x1 + w2 * x2 + bias
            pred = step(net)
            err = target - pred
            if err != 0:
                w1 += lr * err * x1
                w2 += lr * err * x2
                bias += lr * err
                errors += 1
        print(f"Epoch {epoch}: w1 = {w1:.2f}, w2 = {w2:.2f}, bias = {bias:.2f}")
        if errors == 0:
            break
    return w1, w2, bias

if __name__ == "__main__":
    w1, w2, b = train_and_perceptron()
    print("\nTesting Trained AND Gate:")
    for x1, x2 in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        out = step(w1 * x1 + w2 * x2 + b)
        print(f"  {x1} AND {x2} = {out}")

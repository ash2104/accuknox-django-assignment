# Accuknox Django Trainee Assignment

## Candidate Details

**Name: Ayush Anil Mangrule**

---

# Question 1

## Are Django signals executed synchronously or asynchronously by default?

### Answer

Django signals are executed synchronously by default.

### Proof

A `post_save` signal was connected to `TestModel`. The signal handler included a delay using `time.sleep(5)`.

### Signal Code

```python
@receiver(post_save, sender=TestModel)
def test_signal(sender, instance, **kwargs):
    print("Signal started")
    time.sleep(5)
    print("Signal finished")
```

### Output

```text
Signal started
Signal finished
<TestModel: Test User 2>
```

### Conclusion

The object creation call waits until the signal handler completes execution. Therefore, Django signals execute synchronously by default.

---

# Question 2

## Do Django signals run in the same thread as the caller?

### Answer

Yes. By default, Django signals run in the same thread as the caller.

### Proof

The thread ID of the caller and the signal handler were printed using:

```python
threading.get_ident()
```

### Output

```text
Caller Thread ID: 20428
Signal Thread ID: 20428
```

### Conclusion

Since both thread IDs are identical, the signal handler executes in the same thread as the caller.

---

# Question 3

## Do Django signals run in the same database transaction as the caller?

### Answer

Yes. By default, Django signals execute in the same database transaction as the caller.

### Proof

A transaction was created using:

```python
with transaction.atomic():
```

Both the caller and signal handler checked whether they were inside an active transaction.

### Output

```text
Caller Transaction: True
Inside Signal
Transaction Active: True
<TestModel: Transaction Test>
```

### Conclusion

The signal handler executes within the same database transaction as the caller.

---

# Rectangle Class

## Requirement

Create a Rectangle class:

* Accepts length and width during initialization.
* Supports iteration.
* Returns length first and width second.

### Code

```python
class Rectangle:
    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def __iter__(self):
        yield {"length": self.length}
        yield {"width": self.width}
```

### Example

```python
rect = Rectangle(10, 5)

for item in rect:
    print(item)
```

### Output

```text
{'length': 10}
{'width': 5}
```

### Conclusion

The Rectangle class satisfies all assignment requirements by supporting iteration and returning length followed by width in the specified format.

---

# Technology Used

* Python 3.10.11
* Django 5.2.15
* SQLite

---

# Repository Structure

```text
accuknox_project/
signals_app/
rectangle.py
manage.py
README.md
```

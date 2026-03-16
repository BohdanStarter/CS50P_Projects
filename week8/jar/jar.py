class Jar:
    def __init__(self, capacity=12):
        if capacity < 0:
            raise ValueError
        self._capacity = capacity
        self.size = 0

    def __str__(self):
        return f"{self.size * '🍪'}"

    def deposit(self, n):
        if (self.capacity - n) < 0 or n < 0 or n > self.capacity:
            raise ValueError
        self.capacity = self.capacity - n
        self.size = self.size + n

    def withdraw(self, n):
        if (self.size - n) < 0 or n < 0 or n > self.size:
            raise ValueError
        self.capacity = self.capacity + n
        self.size = self.size - n

    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self, capacity):
        if 12 < capacity < 0:
            raise ValueError
        self._capacity = capacity - self.size

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, size):
        self._size = size

def main():
    jar = Jar(-12)
    # jar.deposit(n=15)
    # # jar.withdraw(n=1)
    print(jar)


if __name__ == "__main__":
    main()

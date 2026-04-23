import time
import json


class Qsort:

    def __init__(self):
        """Инициализатор."""

        self.__counter = 0
        self.__data = None

    def read_file(self, file):
        """Чтение файла.

        Args:
            file: имя файла.

        Returns:
            self.__data: полученные данные.
        """

        with open(file, 'r') as f:
            dict_random = json.load(f)
            test = {int(key): value for key, value in dict_random.items()}
            self.__data = test

        return self.__data

    def quick_sort(self, arr):
        """Быстрая сортировка.

        Args:
            arr: массив данных.

        Returns:
            отсортированный массив.
        """

        self.__counter += 1

        if len(arr) <= 1:
            return arr

        pivot = arr[len(arr) // 2]

        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]

        return self.quick_sort(left) + middle + self.quick_sort(right)

    def measure_time(self,size):
        """Измерение времени работы алгоритма быстрой сортировки.

        Args:
            size: размер массива.

        Returns:
            times[1]: медиана времени выполнения.
        """

        beginning_array = self.__data[size]
        times = []

        for _ in range(3):
            array = beginning_array.copy()
            start_time = time.perf_counter()

            self.quick_sort(array)

            finish_time = time.perf_counter()
            times.append(finish_time - start_time)

        times.sort()

        return times[1]

    def measure_iteration(self,size):
        """Измерение итераций при работе алгоритма быстрой сортировки.

        Args:
            size: размер массива.

        Returns:
            self.__counter: число итераций.
        """

        beginning_array = self.__data[size]
        array = beginning_array.copy()
        self.__counter = 0

        self.quick_sort(array)

        return self.__counter

    def result(self):
        """Вывод результатов измерений времени и итераций."""

        self.read_file("test_data.json")

        result = []

        for size in sorted(self.__data.keys()):
            result.append((size,self.measure_time(size),self.measure_iteration(size)))

        print('Время работы:')
        print('размер | время(с) | итерации')
        print('-' * 40)

        for values in result:
            size,median_time,median_iteration = values
            print(f'{size} | {median_time:.6f} | {median_iteration}')



if __name__ == "__main__":
    sorter = Qsort()
    sorter.result()


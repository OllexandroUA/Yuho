from bubblesort import sort1 as b_sort1
# from bubblesort import sort2 as b_sort2
from utils import measure_time
from random import randint
from insertionsort import sort as n_sort
from mergesort import sort as m_sort

data = [randint(1, 5000) for _ in range(50000)]

@measure_time
def bubble_sort_optimize(arr):
    b_sort1(arr)

# @measure_time
# def bubble_sort_not_optimize(arr):
#     b_sort2(arr)

bubble_sort_optimize(data)
# bubble_sort_not_optimize(data)

@measure_time
def insertion_sort(arr):
    n_sort(arr)

insertion_sort(data)

@measure_time
def merge_sort(arr):
    m_sort(arr)

merge_sort(data)
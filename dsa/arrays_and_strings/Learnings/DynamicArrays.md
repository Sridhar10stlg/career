# Dynamic Arrays

Dynamic Arrays are a much more common alternative to static arrays. They are useful because they can grow as elements are added. In JavaScript and Python, these are the default arrays.

Unlike static arrays, with dynamic arrays we don’t have to specify a size upon initialization.

In different languages, dynamic arrays may be assigned a default size - Java being 10 and C# being 4. Regardless, these are automatically resized at runtime as the arrays grow.

## Dynamic Array Insertion

When inserting at the end of a dynamic array, the next empty space is found and the element is inserted there. Consider an array of size 3 where we push elements into it until we run out of space.

Append 9

```text
self.arr
0
4
7
$0
$4
$8
```

The length equals the capacity, so there is no room for 9.

```python
# Insert n in the last position of the array
def pushback(self, n):
    if self.length == self.capacity:
        self.resize()
        
    # insert at next empty position
    self.arr[self.length] = n
    self.length += 1
```

RAM · byte addresses

```text
0
$0
$4
$8
```

Write 0 at address $0.

## Resize

Since the array is dynamic in size, we can continue to add elements. But it's not magic, this is achieved by copying over the values to a new static array that is double the size of the original. This means that the resulting array will be of size 6 and will have new space allocated for it in memory. The following visual and code demonstrates this resize operation.

Double the capacity

```text
self.arr
0
4
7
$0
$4
$8
```

All three slots are full. Double the capacity to six.

```python
def resize(self):
    # Create new array of double capacity
    self.capacity = 2 * self.capacity
    newArr = [0] * self.capacity 

    # Copy elements to newArr
    for i in range(self.length):
        newArr[i] = self.arr[i]
    self.arr = newArr
```

When all the elements from the first array have been copied over, the first static array will be deallocated.

Adding elements to a dynamic array runs in O(1) amortized time.

Amortized time complexity is the average time taken per operation over a sequence of operations. The resize operation itself is O(n), but since it is not performed every time we add an element, the average time taken per operation is O(1). But this is only the case if we double the size of the array when we run out of space.

## Why double the capacity?

The visual below shows a resulting array of size 8. Now imagine that we wanted to dynamically fill it up and we started with a size 1 array. We would add 5, double the space to add 6, double that space to add 7 and 8, double that space to add 9, 10, 11 and 12.

length = 1 · capacity = 1

```text
5
```

| Appends | Copies | Writes | Total |
| --- | --- | --- | --- |
| 1 | 0 | 1 | |

Append 5 at index 0.

The size of the above array went from 1 -> 2 -> 4 -> 8.

To analyze the time complexity we have to take into consideration the sum of all the operations that occured before the last one since we would not have gotten to the resulting array without these operations. To achieve an array of size 8, we would have to perform 1+2+4+8=15 operations, which includes the resize operations.

The pattern here is that the last term (the dominating term) is always greater than or equal to the sum of all the terms before it. In this case, 1+2+4=7, and 7<8. Add in the 8 to the 7, we get a total of 15 operations to create the resulting array of size 8.

Starting with one slot, each resize doubles the capacity. For n>0 appends, the final capacity is less than 2n. The copies at all resizes add up to one less than that capacity. Counting the n original writes, the total is less than 3n, so each append takes O(1) amortized time.

Since inserting n elements into a dynamic array is O(n), the amortized time complexity of inserting a single element is O(1).

With time complexity, we are concerned with asymptotic analysis. This means we care about how quickly the runtime grows as the input size grows. We don't distinguish between O(2n) and O(n) because the runtime grows linearly with the input size, even if the constant is doubled.
With time complexity analysis, we typically drop constant terms and coefficients.

## Other Operations

Inserting or removing from the middle of a dynamic array would be similar to a static array. We would have to shift elements to the right or left to make space for the new element or to fill the gap left by the removed element. This would run in O(n) time.

## Time Complexity

| Operation | Big-O Time | Notes |
| --- | --- | --- |
| Access | O(1) | |
| Insertion | O(1)\* | O(n) if insertion in the middle since shifting will be required |
| Deletion | O(1)\* | O(n) if deletion in the middle since shifting will be required |

C

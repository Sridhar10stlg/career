# Static vs Dynamic Arrays

## Question

What is the difference between static and dynamic arrays?

Why do languages like Python and JavaScript use dynamic arrays, and which other languages still support static arrays — and how?

---

## Answer

## Static Arrays

A static array has a **fixed size**, decided at the time it's created. It can never grow or shrink.

```text
int arr[5];   // exactly 5 ints, forever
```

- Memory is one contiguous block, sized exactly for that capacity — nothing more.
- If you need more room, there is no "resize." You must create a brand-new array and copy every element over yourself.
- Because the size never changes, access is simple, predictable, and very fast — no hidden bookkeeping.

**Real-world analogy:** a static array is like a parking lot with exactly 5 painted spaces. If a 6th car shows up, it cannot park there — you'd need to build an entirely new lot somewhere else and move all the cars.

---

## Dynamic Arrays

A dynamic array can **grow (or shrink) at runtime**.

Under the hood, it is still backed by one contiguous block of memory — the "dynamic" part is automation layered on top of a static array:

1. The array starts with some capacity (say, room for 4 elements).
2. When you add an element and it's full, the runtime:
   - allocates a **new, bigger** block (commonly ~2x the old size),
   - copies all existing elements into it,
   - frees the old block,
   - and only then adds the new element.
3. This growth happens automatically — you never manage it yourself.

```text
myList = [1, 2, 3, 4]      # capacity 4, full
myList.append(5)           # triggers resize:
                            # 1. allocate new block (capacity 8)
                            # 2. copy [1,2,3,4] over
                            # 3. free old block
                            # 4. insert 5
```

This is also *why* appending to a dynamic array is described as **O(1) amortized**: most appends are instant (just drop the value in spare capacity), but occasionally one append triggers an O(n) copy. Averaged over many appends, the cost works out to O(1) per append.

**Real-world analogy:** a dynamic array is like that same parking lot, except whenever it fills up, a crew instantly builds a new lot twice the size right next door, moves every car over, and demolishes the old lot — all before you even notice. You just see "there's always room."

---

## Why Python and JavaScript Default to Dynamic Arrays

Both languages are designed to make everyday scripting easy, not to give you fine-grained memory control:

- You rarely know the final size of a collection ahead of time (parsing input, building up results in a loop, etc.). Forcing a fixed size would constantly get in the way.
- Python's `list` and JavaScript's `Array` *are* dynamic arrays under the hood:
  - CPython's `list` over-allocates extra capacity beyond the current length, so repeated `append()` calls don't resize every single time.
  - V8 (JS engine) does something conceptually similar for arrays of primitives.
- The runtime hides all the resize-and-copy mechanics from you — you just call `.append()` / `.push()` and it "magically" always works.

---

## Languages That Still Expose Static Arrays

Many languages give you **both**, but make you choose explicitly:

| Language | Static (fixed-size) | Dynamic (resizable) |
|---|---|---|
| C | `int arr[5]` | (no built-in dynamic type — manual `malloc`/`realloc`) |
| C++ | `int arr[5]` | `std::vector<int>` |
| Java | `int[] arr = new int[5]` | `ArrayList<Integer>` |
| Go | `[5]int` (fixed-size value type) | `[]int` (slice — dynamic wrapper around an array) |
| Rust | `[i32; 5]` (fixed-size, stack) | `Vec<i32>` (heap-allocated, growable) |

The pattern is consistent across all of them: a **static array** is the raw, low-level building block — fixed size, no hidden cost, full control. A **dynamic array** is that same static array with automatic resize-and-copy logic layered on top, exposed either as:

- the language's *default* collection type (Python `list`, JS `Array`), or
- a separate, explicitly-named type you opt into (`std::vector`, `ArrayList`, `Vec`, `slice`).

---

## Summary

```text
Static array  = fixed-size contiguous block, manual resizing, max control
Dynamic array = static array + automatic "grow, copy, replace" logic
```

| | Static Array | Dynamic Array |
|---|---|---|
| Size | Fixed at creation | Grows/shrinks automatically |
| Resize cost | N/A (must do manually) | O(n) occasionally, O(1) amortized overall |
| Memory | Exactly what you asked for | Often over-allocated (spare capacity) |
| Examples | C arrays, Java `int[]`, Rust `[T; N]` | Python `list`, JS `Array`, `std::vector`, `ArrayList`, `Vec` |

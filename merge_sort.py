
def merge_sort(arr):
    """
    Recursive Merge Sort function.
    Divides the array into halves and merges them in sorted order.
    """
    if len(arr) > 1:
        mid = len(arr) // 2  # Find the middle index
        left_half = arr[:mid]
        right_half = arr[mid:]

        # Recursively sort both halves
        merge_sort(left_half)
        merge_sort(right_half)

        i = j = k = 0

        # Merge the sorted halves
        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
            k += 1

        # Add any remaining elements
        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1


def main():
    print("⚙️ Merge Sort Algorithm 🔢")
    try:
        elements = input("Enter numbers separated by spaces: ")
        arr = [int(x) for x in elements.split()]
        print(f"Original array: {arr}")
        merge_sort(arr)
        print(f"✅ Sorted array: {arr}")
    except ValueError:
        print("⚠️ Please enter valid integers only!")


if __name__ == "__main__":
    main()

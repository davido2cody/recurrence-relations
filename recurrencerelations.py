def recurrence_analysis():
    print("📊 Recurrence Relations and Time Complexities:\n")

    # Factorial
    print("1️⃣ Factorial Function")
    print("Recurrence: T(n) = T(n-1) + O(1)")
    print("Time Complexity: O(n)\n")

    # Fibonacci
    print("2️⃣ Fibonacci Function")
    print("Recurrence: T(n) = T(n-1) + T(n-2) + O(1)")
    print("Time Complexity: O(2^n)\n")

    # Binary Search
    print("3️⃣ Binary Search")
    print("Recurrence: T(n) = T(n/2) + O(1)")
    print("Time Complexity: O(log n)\n")

    # Merge Sort
    print("4️⃣ Merge Sort")
    print("Recurrence: T(n) = 2T(n/2) + O(n)")
    print("Time Complexity: O(n log n)\n")

# Run the analysis
recurrence_analysis()

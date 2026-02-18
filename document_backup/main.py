from app.statistics import calculate_mode

def main():
    print("--- Statistical Mode Toolkit Demo ---")
    
    # Example 1: Single Mode
    data1 = [1, 2, 2, 3, 4, 4, 4, 5]
    print(f"Dataset 1: {data1}")
    print(f"Mode(s): {calculate_mode(data1)}")
    
    print("-" * 30)
    
    # Example 2: Multimodal
    data2 = ["apple", "banana", "apple", "cherry", "banana"]
    print(f"Dataset 2: {data2}")
    print(f"Mode(s): {calculate_mode(data2)}")
    
    print("-" * 30)
    
    # Example 3: Uniform distribution
    data3 = [10, 20, 30]
    print(f"Dataset 3: {data3}")
    print(f"Mode(s): {calculate_mode(data3)}")

if __name__ == "__main__":
    main()

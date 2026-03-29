from decimal import Decimal, InvalidOperation

def find_combinations(numbers, target, max_combinations=1000):
    """
    Finds unique combinations of numbers from the given list that add up to the target.
    Optimized to efficiently handle lists of up to 100 items by carefully pruning the search space.
    """
    # Sort the numbers to enable aggressive pruning and handle duplicates easily
    numbers.sort()
    
    # Pre-calculate suffix sums for pruning: suffix_sums[i] represents 
    # the maximum sum possible using elements from index i to the end.
    # This prevents us from going down paths that obviously won't have enough remaining sum.
    suffix_sums = [Decimal('0')] * (len(numbers) + 1)
    for i in range(len(numbers) - 1, -1, -1):
        suffix_sums[i] = suffix_sums[i+1] + numbers[i]
        
    has_negative = any(n < 0 for n in numbers)
    result = []

    def backtrack(start, current_sum, current_combination):
        # Safety limit for huge inputs to prevent indefinite hanging
        if len(result) >= max_combinations:
            return

        # If we hit target and have actual numbers, record this combination
        if current_sum == target and current_combination:
            result.append(list(current_combination))
            
        # Pruning 1: If adding all remaining elements still wouldn't reach the target, give up
        if not has_negative and current_sum + suffix_sums[start] < target:
            return
            
        for i in range(start, len(numbers)):
            # Skip duplicates to avoid duplicate combinations
            if i > start and numbers[i] == numbers[i-1]:
                continue
                
            # Pruning 2: If we shoot past the target (and numbers are sorted/positive), 
            # all upcoming numbers will also shoot past, so we can safely break out early
            if not has_negative and current_sum + numbers[i] > target:
                break
                
            current_combination.append(numbers[i])
            backtrack(i + 1, current_sum + numbers[i], current_combination)
            current_combination.pop()

    backtrack(0, Decimal('0'), [])
    return result

if __name__ == "__main__":
    print("--- Subset Sum Finder ---")
    try:
        user_input = input("Enter a list of numbers separated by space (e.g., 10 1 2 7 6 1 5): ")
        numbers = [Decimal(x) for x in user_input.split()]
        
        target_input = input("Enter the target number: ")
        target = Decimal(target_input)
        
        combinations = find_combinations(numbers, target)
        
        if combinations:
            print(f"\nFound {len(combinations)} combination(s) that add up to {target}:")
            for combo in combinations:
                print(f"  [{', '.join(str(x) for x in combo)}]")
        else:
            print(f"\nNo combinations found that add up to {target}.")
            
    except (ValueError, InvalidOperation):
        print("\nError: Invalid input. Please ensure you only enter valid numbers.")

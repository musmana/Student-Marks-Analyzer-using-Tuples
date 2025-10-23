# Student Marks Analyzer using Tuples

# Function to create marks tuple
def create_marks_tuple():
    print("\n" + "=" * 50)
    print("          ENTER STUDENT MARKS")
    print("=" * 50)
    
    subjects = ["Mathematics", "Physics", "Chemistry", "English", "Computer Science"]
    marks = []
    
    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter marks for {subject} (0-100): "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("❌ Error: Marks must be between 0 and 100!")
            except ValueError:
                print("❌ Error: Please enter a valid number!")
    
    marks_tuple = tuple(marks)
    print(f"✓ Marks tuple created: {marks_tuple}")
    return marks_tuple, subjects

# Function to analyze marks
def analyze_marks(marks_tuple, subjects):
    if not marks_tuple:
        print("❌ No marks data available!")
        return
    
    print("\n" + "=" * 60)
    print("               MARKS ANALYSIS REPORT")
    print("=" * 60)
    
    # Display individual subject marks
    print("\n📊 SUBJECT-WISE MARKS:")
    print("-" * 40)
    for i, (subject, mark) in enumerate(zip(subjects, marks_tuple), 1):
        print(f"{i:>2}. {subject:<18}: {mark:>6.2f}")
    
    # Calculate statistics
    total_marks = sum(marks_tuple)
    highest_mark = max(marks_tuple)
    lowest_mark = min(marks_tuple)
    average_mark = total_marks / len(marks_tuple)
    
    # Find subject names for highest and lowest marks
    highest_subject = subjects[marks_tuple.index(highest_mark)]
    lowest_subject = subjects[marks_tuple.index(lowest_mark)]
    
    print("\n📈 PERFORMANCE STATISTICS:")
    print("-" * 40)
    print(f"Total Marks    : {total_marks:>8.2f}/500")
    print(f"Average Marks  : {average_mark:>8.2f}")
    print(f"Highest Marks  : {highest_mark:>8.2f} ({highest_subject})")
    print(f"Lowest Marks   : {lowest_mark:>8.2f} ({lowest_subject})")
    print(f"Mark Range     : {highest_mark - lowest_mark:>8.2f}")
    
    # Calculate percentage and grade
    percentage = (total_marks / (len(marks_tuple) * 100)) * 100
    print(f"Percentage     : {percentage:>8.2f}%")
    
    # Determine grade
    grade = determine_grade(percentage)
    print(f"Overall Grade  : {grade:>8}")
    
    print("=" * 60)

# Function to determine grade
def determine_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    elif percentage >= 40:
        return "E"
    else:
        return "F"

# Function to demonstrate tuple operations
def demonstrate_tuple_operations(marks_tuple, subjects):
    if not marks_tuple:
        print("❌ No marks data available!")
        return
    
    print("\n" + "=" * 60)
    print("           TUPLE OPERATIONS DEMONSTRATION")
    print("=" * 60)
    
    print("1. ORIGINAL TUPLE:")
    print(f"   Marks Tuple: {marks_tuple}")
    print(f"   Type: {type(marks_tuple)}")
    
    print("\n2. TUPLE ACCESS OPERATIONS:")
    print(f"   First element (Mathematics): {marks_tuple[0]}")
    print(f"   Last element (Computer Science): {marks_tuple[-1]}")
    print(f"   Slice (First 3 subjects): {marks_tuple[:3]}")
    print(f"   Slice (Last 2 subjects): {marks_tuple[-2:]}")
    
    print("\n3. TUPLE FUNCTIONS:")
    print(f"   Length: {len(marks_tuple)} subjects")
    print(f"   Maximum: {max(marks_tuple)}")
    print(f"   Minimum: {min(marks_tuple)}")
    print(f"   Sum: {sum(marks_tuple)}")
    print(f"   Sorted (new tuple): {tuple(sorted(marks_tuple))}")
    
    print("\n4. TUPLE ITERATION:")
    print("   Subject-wise marks:")
    for subject, mark in zip(subjects, marks_tuple):
        print(f"     {subject}: {mark}")
    
    print("\n5. MEMBERSHIP TESTING:")
    test_mark = 85.0
    print(f"   Is {test_mark} in marks? {test_mark in marks_tuple}")
    print(f"   Is 150 in marks? {150 in marks_tuple}")
    
    print("=" * 60)

# Function to modify marks using list conversion
def modify_marks(marks_tuple, subjects):
    if not marks_tuple:
        print("❌ No marks data available!")
        return marks_tuple
    
    print("\n" + "=" * 50)
    print("          MODIFY MARKS")
    print("=" * 50)
    
    # Display current marks
    print("Current Marks:")
    print("-" * 30)
    for i, (subject, mark) in enumerate(zip(subjects, marks_tuple), 1):
        print(f"{i}. {subject}: {mark}")
    print("-" * 30)
    
    try:
        subject_choice = int(input(f"\nEnter subject number to modify (1-{len(subjects)}): "))
        if 1 <= subject_choice <= len(subjects):
            subject_index = subject_choice - 1
            current_mark = marks_tuple[subject_index]
            
            print(f"\nModifying {subjects[subject_index]} (Current: {current_mark})")
            
            while True:
                try:
                    new_mark = float(input("Enter new marks (0-100): "))
                    if 0 <= new_mark <= 100:
                        break
                    else:
                        print("❌ Error: Marks must be between 0 and 100!")
                except ValueError:
                    print("❌ Error: Please enter a valid number!")
            
            # Convert tuple to list, modify, and convert back to tuple
            print("\n🔄 CONVERSION PROCESS:")
            print(f"Original tuple: {marks_tuple}")
            
            marks_list = list(marks_tuple)
            print(f"Converted to list: {marks_list}")
            
            marks_list[subject_index] = new_mark
            print(f"Modified list: {marks_list}")
            
            new_marks_tuple = tuple(marks_list)
            print(f"Converted back to tuple: {new_marks_tuple}")
            
            print(f"\n✓ Successfully updated {subjects[subject_index]} from {current_mark} to {new_mark}")
            return new_marks_tuple
        else:
            print("❌ Invalid subject number!")
            return marks_tuple
    except ValueError:
        print("❌ Error: Please enter a valid number!")
        return marks_tuple

# Function to compare tuple vs list
def demonstrate_tuple_vs_list(marks_tuple):
    if not marks_tuple:
        print("❌ No marks data available!")
        return
    
    print("\n" + "=" * 60)
    print("           TUPLE vs LIST COMPARISON")
    print("=" * 60)
    
    print("1. MUTABILITY:")
    print("   Tuple (Immutable):")
    print(f"   marks_tuple = {marks_tuple}")
    print("   ❌ marks_tuple[0] = 95  # This would raise TypeError")
    
    print("\n   List (Mutable):")
    marks_list = list(marks_tuple)
    print(f"   marks_list = {marks_list}")
    marks_list[0] = 95
    print(f"   ✓ marks_list[0] = 95  # Successfully modified")
    print(f"   marks_list = {marks_list}")
    
    print("\n2. PERFORMANCE:")
    print("   ✓ Tuples are faster than lists")
    print("   ✓ Tuples use less memory than lists")
    print("   ✓ Use tuples for fixed data, lists for dynamic data")
    
    print("\n3. USE CASES:")
    print("   Tuple Use Cases:")
    print("   - Student marks (fixed set of subjects)")
    print("   - Coordinates (x, y, z)")
    print("   - Database records")
    print("   - Function return multiple values")
    
    print("\n   List Use Cases:")
    print("   - Shopping cart items")
    print("   - Student names (can add/remove)")
    print("   - To-do list items")
    print("   - Dynamic data collections")
    
    print("\n4. MEMORY COMPARISON:")
    import sys
    tuple_size = sys.getsizeof(marks_tuple)
    list_size = sys.getsizeof(marks_list)
    print(f"   Tuple memory usage: {tuple_size} bytes")
    print(f"   List memory usage: {list_size} bytes")
    print(f"   Difference: {list_size - tuple_size} bytes (List uses more memory)")
    
    print("=" * 60)

# Function to show detailed subject analysis
def detailed_subject_analysis(marks_tuple, subjects):
    if not marks_tuple:
        print("❌ No marks data available!")
        return
    
    print("\n" + "=" * 60)
    print("           DETAILED SUBJECT ANALYSIS")
    print("=" * 60)
    
    # Calculate subject performance categories
    excellent = [(subjects[i], mark) for i, mark in enumerate(marks_tuple) if mark >= 90]
    good = [(subjects[i], mark) for i, mark in enumerate(marks_tuple) if 75 <= mark < 90]
    average = [(subjects[i], mark) for i, mark in enumerate(marks_tuple) if 50 <= mark < 75]
    poor = [(subjects[i], mark) for i, mark in enumerate(marks_tuple) if mark < 50]
    
    print("\n📊 PERFORMANCE CATEGORIES:")
    print("-" * 40)
    print(f"Excellent (90-100): {len(excellent)} subjects")
    for subject, mark in excellent:
        print(f"  ✓ {subject}: {mark}")
    
    print(f"\nGood (75-89): {len(good)} subjects")
    for subject, mark in good:
        print(f"  ↳ {subject}: {mark}")
    
    print(f"\nAverage (50-74): {len(average)} subjects")
    for subject, mark in average:
        print(f"  ○ {subject}: {mark}")
    
    print(f"\nNeeds Improvement (<50): {len(poor)} subjects")
    for subject, mark in poor:
        print(f"  ⚠ {subject}: {mark}")
    
    # Recommendations
    if poor:
        print(f"\n💡 RECOMMENDATIONS:")
        print("Focus on improving these subjects:")
        for subject, mark in poor:
            print(f"  - {subject} (Current: {mark}, Target: ≥50)")
    
    print("=" * 60)

# Main menu program
def main():
    marks_tuple = ()
    subjects = ["Mathematics", "Physics", "Chemistry", "English", "Computer Science"]
    
    print("=" * 70)
    print("           STUDENT MARKS ANALYZER")
    print("                 (Using Tuples)")
    print("=" * 70)
    print("Welcome to the Student Marks Analysis System!")
    print("Analyze your academic performance effectively.")
    
    while True:
        print("\n" + "=" * 60)
        print("                 MAIN MENU")
        print("=" * 60)
        print("1. Create/Enter Marks")
        print("2. Analyze Marks")
        print("3. Modify Marks (Tuple → List → Tuple)")
        print("4. Demonstrate Tuple Operations")
        print("5. Tuple vs List Comparison")
        print("6. Detailed Subject Analysis")
        print("7. Display Current Marks")
        print("8. Exit")
        print("=" * 60)
        
        try:
            choice = input("Enter your choice (1-8): ").strip()
            
            if choice == '1':
                marks_tuple, subjects = create_marks_tuple()
            elif choice == '2':
                analyze_marks(marks_tuple, subjects)
            elif choice == '3':
                marks_tuple = modify_marks(marks_tuple, subjects)
            elif choice == '4':
                demonstrate_tuple_operations(marks_tuple, subjects)
            elif choice == '5':
                demonstrate_tuple_vs_list(marks_tuple)
            elif choice == '6':
                detailed_subject_analysis(marks_tuple, subjects)
            elif choice == '7':
                if marks_tuple:
                    print(f"\nCurrent Marks: {marks_tuple}")
                    for subject, mark in zip(subjects, marks_tuple):
                        print(f"  {subject}: {mark}")
                else:
                    print("❌ No marks data available!")
            elif choice == '8':
                print("\n" + "=" * 50)
                print("    Thank you for using Student Marks Analyzer!")
                if marks_tuple:
                    print(f"    Final Marks: {marks_tuple}")
                    percentage = (sum(marks_tuple) / (len(marks_tuple) * 100)) * 100
                    print(f"    Final Percentage: {percentage:.2f}%")
                print("=" * 50)
                break
            else:
                print("❌ Invalid choice! Please enter a number between 1-8.")
                
        except ValueError:
            print("❌ Error: Please enter a valid number!")
        except KeyboardInterrupt:
            print("\n\n⚠ Program interrupted by user. Exiting...")
            break
        except Exception as e:
            print(f"❌ An unexpected error occurred: {e}")

# Run the program
if __name__ == "__main__":
    main()
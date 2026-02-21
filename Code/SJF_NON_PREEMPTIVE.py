def sjf_non_preemptive(processes, burst_times):
    """
    Implement Shortest Job First (SJF) Non-Preemptive scheduling algorithm.
    Calculates waiting time, turnaround time, and displays results with Gantt chart.
    """
    
    n = len(processes)

    # Sort processes by burst time using indices
    # Create list of indices to track original process order
    indices = list(range(n))

    # Sort indices based on burst_times (shortest first)
    indices.sort(key=lambda i: burst_times[i])

    # Build sorted arrays based on sorted indices
    sorted_processes = [processes[i] for i in indices]
    sorted_burst = [burst_times[i] for i in indices]

    # Initialize arrays for time calculations
    waiting_time = [0] * n
    turn_around_time = [0] * n
    completion_time = [0] * n

    # Calculate waiting time for each process
    # First process has 0 waiting time, others wait for previous processes to complete
    for i in range(1, n):
        # waiting time = previous waiting time + previous burst time
        waiting_time[i] = waiting_time[i - 1] + sorted_burst[i - 1]

    # Calculate turnaround time and completion time for each process
    for i in range(n):
        # Turnaround time = waiting time + burst time
        turn_around_time[i] = waiting_time[i] + sorted_burst[i]
        # Completion time = turnaround time (since arrival time = 0 for all)
        completion_time[i] = turn_around_time[i]

    # Calculate average times
    avg_waiting_time = sum(waiting_time) / n
    avg_turnaround_time = sum(turn_around_time) / n

    # Display results table
    print_table(sorted_processes, sorted_burst, waiting_time, turn_around_time)

    # Print average times
    print(f"\n{'Average Waiting Time:':<40}{avg_waiting_time:.2f}")
    print(f"{'Average Turn Around Time:':<40}{avg_turnaround_time:.2f}")
    print("="*70)

    # Display ready queue
    display_ready_queue(sorted_processes, sorted_burst)

    # Display Gantt chart
    gantt_chart(sorted_processes, sorted_burst, completion_time)
    print()


def get_valid_integer(prompt, min_value=1):
    """
    Helper function to get valid integer input from user.
    Only accepts positive integers, rejects any non-numeric input.
    """
    while True:
        user_input = input(prompt).strip()
        
        # Check if input is empty
        if not user_input:
            print("Error: Input cannot be empty. Please enter a number.")
            continue
        
        # Check if input contains only digits
        if not user_input.isdigit():
            print(f"Error: Invalid input. Please enter only numeric values (no letters, symbols, or spaces).")
            continue
        
        # Convert to integer
        value = int(user_input)
        
        # Check if value meets minimum requirement
        if value < min_value:
            print(f"Error: Value must be at least {min_value}.")
            continue
        
        return value


def get_valid_menu_choice():
    """
    Helper function to get valid menu choice.
    Accepts options 1, 2, or 3.
    """
    while True:
        user_input = input("\nEnter your choice (1/2/3): ").strip()
        
        # Check if input is empty
        if not user_input:
            print("Error: Input cannot be empty. Please enter 1, 2, or 3.")
            continue
        
        # Check if input contains only digits
        if not user_input.isdigit():
            print("Error: Invalid input. Please enter only numeric values.")
            continue
        
        # Check if choice is valid
        if user_input not in ['1', '2', '3']:
            print("Error: Please enter 1, 2, or 3 only.")
            continue
        
        return user_input


def get_user_input():
    """
    Get user input for number of processes and their burst times.
    Uses validation functions to ensure valid input.
    """
    
    print("\n" + "="*70)
    print("SHORTEST JOB FIRST (SJF) SCHEDULING - USER INPUT MODE")
    print("="*70)
    
    # Get number of processes with validation
    num_processes = get_valid_integer("\nEnter the number of processes: ", min_value=1)
    
    # Empty lists to store processes and burst times
    processes = []
    burst_times = []
    
    # Get burst time for each process
    print("\nEnter burst time for each process:")
    for i in range(1, num_processes + 1):
        burst_time = get_valid_integer(f"Process {i} - Burst Time: ", min_value=1)
        processes.append(i)
        burst_times.append(burst_time)
    
    return processes, burst_times

def display_ready_queue(processes, burst_times):
    # Output ready queue for current table
    print(f"\nReady queue: {processes}")

def gantt_chart(process, burst_times, completion_times):
    """
    Display a visual Gantt chart showing process execution timeline.
    Shows each process as a box with its duration and completion times.
    """
    # Inform user that gantt chart will be displayed
    print("\nGantt Chart:\n")

    # Create an empty string to store boxes and process numbers
    box_line = ""

    # String to store labels for chart
    # First label is 0 (arrival time = 0 for P1)
    label_line = "0"

    # Iterate through each process to generate a gantt box for
    # each process depending on its burst time
    for i in range(len(process)):
        # Store duration of process in process_duration
        process_duration = burst_times[i]
        # Calculate width of gantt box for process
        width_box = process_duration * 2 

        # Create label of process
        box_label = f"P{process[i]}"
        # Create box of gantt chart
        # '.center(width_box)' ensures that the label is at center of box
        box = "| " + box_label.center(width_box) + " "
        # Add box to line to be displayed
        box_line += box

        # Calculate width of segment of one process
        # '| P1 |' is one segment
        # 3 includes "| " and " " (3 characters)
        segment_width = width_box + 3

        # Calculate how many spaces to leave before writing label (depend on digits of completion time)
        space_number = segment_width - len(str(completion_times[i]))

        # Add spacing and time to label line
        label_line += " " * space_number + str(completion_times[i])
    
    # End chart with bar by adding | at right end
    box_line += "|"
    # Display chart
    print(box_line)

    # Display labels for gantt chart
    print(label_line)

def print_table(processes, burst_times, waiting_times, turn_around_times):
    """
    Print a formatted table showing scheduling results.
    Displays process number, burst time, waiting time, and turnaround time.
    """
    print("\n" + "="*70)
    print("SHORTEST JOB FIRST (SJF) SCHEDULING - RESULTS")
    print("="*70)
    print(f"\n{'Process Number':<20}{'Burst Time':<15}{'Waiting Time':<15}{'Turn Around Time':<20}")
    print("-" * 70)

    # Print each process details
    for i in range(len(processes)):
        print(f"{processes[i]:^20}{burst_times[i]:^15}{waiting_times[i]:^15}{turn_around_times[i]:^20}")

def main():
    """
    Main function - this is where the program starts.
    Shows a menu and lets user choose what to do.
    """
    print("\n" + "="*70)
    print("Shortest Job First (SJF) - Non-Preemptive Scheduling")
    print("="*70)

    # Keep showing menu until user chooses to exit
    while True:
        print("\nPlease select an option:")
        print("1. Run Pre-defined Example")
        print("2. Run SJF Scheduling with User Input")
        print("3. Exit")
        
        choice = get_valid_menu_choice()
        
        if choice == '1':
            # Run pre-defined example
            print("\n" + "-" * 30 + " Shortest-Job-First CPU algorithm " + "-" * 30)
            print("Example of SJF with Pre-defined Data:\n")
            
            # Pre-defined processes, burst times
            # List to store all process numbers
            processes = [1, 2, 3]
            # List to store burst time of all processes
            burst_times = [6, 2, 9]
            
            # Run SJF scheduling algorithm on pre-defined data
            sjf_non_preemptive(processes, burst_times)
            
        elif choice == '2':
            # Get user input for processes and burst times
            processes, burst_times = get_user_input()
            
            # Run SJF scheduling algorithm
            sjf_non_preemptive(processes, burst_times)
            
        elif choice == '3':
            # Exit the program
            print("\nThank you for using the SJF Scheduling Program!")
            print("="*70 + "\n")
            break


# Program entry point
if __name__ == "__main__":
    main()
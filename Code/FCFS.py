#Declaration of functions for FCFS CPU Scheduling Algorithm

#Function to calculate CT, TAT, WT, ATAT, AWT
def calculations(process, burst_times, arrival_times):
    #Give time a pre-defined value of 0
    time = 0
    
    #Empty lists for completion, turn around and waiting times
    completion_times = []
    turn_around_times = []
    waiting_times = []
    
    #Iterate number of times as number of processes
    for i in range(len(process)):
        #Ensure that the current process is executed completely
        if arrival_times[i] > time:
            #Update current_time
            time = arrival_times[i]
            
        #Burst time is added to current time
        time += burst_times[i]
        
        #Calculation of completion time
        completion_time = time
        #Adding current completion time to list
        completion_times.append(completion_time)
        
        #Calculation of turn around time
        turn_around_time = completion_time - arrival_times[i]
        #Adding turn around time to list
        turn_around_times.append(turn_around_time)
        
        #Calculate waiting time
        waiting_time = turn_around_time - burst_times[i]
        #Adding waiting time to list
        waiting_times.append(waiting_time)
        
    #Calculate average waiting time  
    avg_waiting_time = sum(waiting_times) / len(process)
        
    #Calculate avearge turn around time
    avg_turn_around_time = sum(turn_around_times) / len(process)
        
    #Return all calculated times
    return completion_times, turn_around_times, waiting_times, avg_waiting_time, avg_turn_around_time
        

#Function to print table
def print_table(process, arrival_times, burst_times, completion_times, waiting_times, turn_around_times):
    print("-" * 95)
    #Use of fixed columns width for better output of table
    #Output header of each columns
    print("{:^17}{:^15}{:^12}{:^17}{:^20}{:^15}".format
    ("Process Number", "Arrival Time", "Burst Time", "Completion Time", "Turn Around Time", "Waiting Time"))
    
    print("-" * 95)
    
    #Loop to iterate through each process
    for i in range(len(process)):
        #Output times for each process
        print("{:^17}{:^15}{:^12}{:^17}{:^20}{:^15}".format
        (process[i], arrival_times[i], burst_times[i], completion_times[i], turn_around_times[i], waiting_times[i]))

#Function for user input of arrival and burst times of processes        
def user_input():
    #Inform user about options for arrival times
    print("\n\n" + "-" * 40 + " USER INPUT FOR FCFS " + "-" * 40)
    
    #Assign flag 'False' to run loop
    is_correct = False     
    
    #Loop to track input of number of processes 
    while is_correct != True:            
        #Prompt user to enter number of processes
        n = input("\nEnter number of processes: ")
        #Validation of input
        n, is_correct = positive_only(n, is_correct)    

    #Input validation for number of processes
    while n <= 0:
        #Error message for invalid input
        print("ERROR: Number of processes must be greater than 0.")
        #Prompt user to re-enter number of processes
        n = int(input("Re-enter number of processes: "))
    
    #Empty lists for processes, burst time
    process_user = []
    burst_times_user = []
    
    #Iterate for number of processes
    for i in range(n):
        #Inform user about Process Number
        print(f"\nProcess Number {i + 1}")
        
        #Assign flag 'False' to run loop
        is_correct = False 
        
        #Loop to track input of burst time 
        while is_correct != True:            
            #Prompt user to enter burst time
            burst_time = input(f"\tEnter burst time: ")
            #Validation of input
            burst_time, is_correct = positive_only(burst_time, is_correct)
            
        #Adding process number and burst time to respective lists
        process_user.append(i + 1)
        burst_times_user.append(burst_time)
            
    #Updating arrival times list    
    arrival_times_user = [0] * n
    
    #Lists of process numbers, arrival and burst times are returned    
    return process_user, arrival_times_user, burst_times_user

#Function for input validation
def positive_only(value, is_correct):
    #Error handling for input of another data type(string, boolean,...)
    try:
        #Verify if input is positive
        if int(value) > 0:
            #Change boolean value of flag
            is_correct = True
            #Return tuple-convert input to integer data type and flag
            return int(value), is_correct
        else:
            #Error message
            print("ERROR: You can only input numbers greater than 0.")
            #Return tuple-Return 0 (to avoid TypeError) and flag
            return 0, is_correct
    except ValueError:
        #Error message
        print("ERROR: You can only input INTEGER.")
        #Return tuple-Return 0 (to avoid TypeError) and flag
        return 0, is_correct

#Function to display gantt chart
def gantt_chart(process, burst_times, completion_times):
    #Inform user that gantt chart will be displayed
    print("\nGantt Chart:\n")

    #Create an empty string to store boxes and process numbers
    box_line = ""

    #String to store labels for chart
    #First label is 0 (arrival time = 0 for P1)
    label_line = "0"

    # Iterate through each process to generate a gantt box for
    # each process depending on its burst time
    for i in range(len(process)):
        #Store duration of process in process_duration
        process_duration = burst_times[i]
        #Calculate width of gantt box for process
        width_box = process_duration * 2 

        #Create label of process
        box_label = f"P{process[i]}"
        #Create box of gantt chart
        # '.center(width_box)' ensures that the label is at center of box
        box = "| " + box_label.center(width_box) + " "
        #Add box to line to be displayed
        box_line += box

        #Calculate width of segment of one process
        # '| P1 |' is one segment
        # 3 includes "| " and " " (3 characters)
        segment_width = width_box + 3

        #Calculate how many spaces to leave before writing label (depend on digits of completion time)
        space_number = segment_width - len(str(completion_times[i]))

        #Add spacing and time to label line
        label_line += " " * space_number + str(completion_times[i])
    
    #End chart with bar by adding | at right end
    box_line += "|"
    #Display chart
    print(box_line)

    #Display labels for gantt chart
    print(label_line)

#Main program

#Inform about FCFS CPU Scheduling Algorithm
print("-" * 30 + " First-Come First-Serve CPU algorithm " + "-" * 30)

print("\nAssuming Arrival Time = 0 for all processes")
print("\nExample of FCFS:\n")

#Pre-defined list of processes, burst times and arrival times

#List to store all process numbers
process = [1, 2, 3]
#List to store burst time of all processes
burst_times = [5, 8, 12]
#Assuming arrival time is 0 for all pre-defined processes
arrival_times = [0,0,0]

#Call calculations function for pre-defined processes        
completion_times, turn_around_times, waiting_times, avg_waiting_time, avg_turn_around_time = calculations(process, burst_times, arrival_times)

#Output table for pre-defined processes
print_table(process, arrival_times, burst_times, completion_times, waiting_times, turn_around_times)

#Ouput ready queue for current table
print(f"\nReady queue: {process}")

#Output AWT and ATAT for the current processes
print(f"\nAverage Waiting Time = {avg_waiting_time:.2f}")
print(f"Average Turn Around Time = {avg_turn_around_time:.2f}")

#Output gantt chart
gantt_chart(process, burst_times, completion_times)

#Function user_input is called for entry of processes
process_user, arrival_times_user, burst_times_user = user_input()

#Call calculations function for user input processes
completion_times, turn_around_times, waiting_times, avg_waiting_time, avg_turn_around_time = calculations(process_user, burst_times_user, arrival_times_user)

print("\nFCFS for data entered: \n")
    
#Output table for pre-defined processes
print_table(process_user, arrival_times_user, burst_times_user, completion_times, waiting_times, turn_around_times)

#Ouput ready queue for table entered by user
print(f"\nReady queue: {process_user}")

#Output AWT and ATAT for the user input processes
print(f"\nAverage Waiting Time = {avg_waiting_time:.2f}")
print(f"Average Turn Around Time = {avg_turn_around_time:.2f}")

#Output gantt chart for user input processes
gantt_chart(process_user, burst_times_user, completion_times)
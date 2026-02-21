#Declaration of functions for RR CPU Scheduling Algorithm

#Function to calculate CT, TAT, WT
def calculations(processes, burst_times, arrival_times, time_quantum):
    #Give current time a pre-defined value of 0(at start, t=0)
    current_time = 0
        
    #Generate correct size of List
    #Store '-1' for each process as completion times are not yet calculated
    completion_times = [-1] * len(processes)
        
    #List to store reduced burst time of each process after each time quantum
    remaining_burst_times = []
    
    #Empty lists to store TAT and WT of processes
    turn_around_times = []
    waiting_times = []
    
    #List to hold all processes at every instant in ready queue
    final_RQ = []

    #List to store duration of each process in execution order
    process_duration = []
        
    #Initially, remaining burst times are similar to initial burst times  
    #Iterate through each element in list burst_times 
    for i in burst_times:
        #Add current burst time in remaining_burst_times
        remaining_burst_times.append(i)
    
    '''
        2 scenarios for Round Robin:
            -Arrival Times for all processes = 0
            -Different Arrival Times for processes
    '''
    
    #Iterate through each element in arrival_times
    #Verify if all of them is 0
    if all(t == 0 for t in arrival_times):
        #Whole loop is repeated until all processes finish 
        #Remaining burst time for each process must be 0
        while not all(t == 0 for t in remaining_burst_times):  
            #Iterate through each process
            for i in range(len(processes)):
                #Check if burst time of current process is not 0 to perform calculations
                if remaining_burst_times[i] > 0:
                    #Add current process number running by CPU to ready queue
                    final_RQ.append(processes[i])
                    #Call function to calculate remaining burst time, update current time, completion time and process duration
                    current_time, remaining_burst_times, completion_times,process_duration = calc_remaining_BT(i, current_time, time_quantum, remaining_burst_times, completion_times,process_duration)

    #Case for different arrival times
    else:
        #Hold processes that are ready to run at each time instant
        ready_queue = []
        #Keep track of whether a process has already been added to ready queue
        added_to_RQ = [False] * len(processes)
        
        #Sort all lists based on arrival times of processes
        processes, burst_times, arrival_times, remaining_burst_times = list_sorting_AT(processes, burst_times, arrival_times, remaining_burst_times)
        
        #Whole loop is repeated until all processes finish 
        #Remaining burst time for each process must be 0
        while not all(t == 0 for t in remaining_burst_times):
            #Iterate through each process
            for i in range(len(processes)):
                #Check if process arrived before current time and is not added to ready queue
                if arrival_times[i] <= current_time and not added_to_RQ[i]:
                    #Add process to ready queue
                    ready_queue.append(i)
                    #Change added to True since process is now in ready queue
                    added_to_RQ[i] = True
                    
            #Case where ready queue is empty
            if not ready_queue:
                #Increase current time by 1
                current_time += 1
                
                #While loop is restarted
                continue
            
            #Remove first(index 0) process from ready queue
            i = ready_queue.pop(0)
            
            #Add current process number running by CPU to ready queue
            final_RQ.append(processes[i])
            
            #Call function to calculate remaining burst time, update current time, completion time and process duration
            current_time, remaining_burst_times, completion_times, process_duration = calc_remaining_BT(i, current_time, time_quantum, remaining_burst_times, completion_times, process_duration)
            
            #Add newly arrived processes to ready queue
            #Iterate through each process
            for j in range(len(processes)):
                #Check if process arrived before current time and is not added to ready queue
                if arrival_times[j] <= current_time and not added_to_RQ[j]:
                    #Add process to ready queue
                    ready_queue.append(j)
                    #Change added to True since process is now in ready queue
                    added_to_RQ[j] = True
            
            #Re-add current process to end of ready queue if it is not finished
            #Check if burst time of current process is not equal to 0    
            if remaining_burst_times[i] > 0:
                #Add process at end of ready queue
                ready_queue.append(i)
        
    #Sort completion times based on process numbers
    completion_times = final_list_sorting(processes, completion_times)
    
    #Return CTs, TATs and WTs
    return completion_times, turn_around_times, waiting_times, final_RQ, process_duration

#Function to sort all lists based on arrival times
def list_sorting_AT(processes, burst_times, arrival_times, remaining_burst_times):
    #Create list of indices which represents positions of processes
    indices = list(range(len(processes)))
        
    #Sort list 'indices' based on arrival times of processes
    #Sort in ascending order of arrival times
    indices.sort(key = lambda i: arrival_times[i])
        
    #Re-arrange list-Sort lists according to indices
    processes = [processes[i] for i in indices]
    burst_times = [burst_times[i] for i in indices]
    arrival_times = [arrival_times[i] for i in indices]
    remaining_burst_times = [remaining_burst_times[i] for i in indices]
    
    #Return all sorted lists
    return processes, burst_times, arrival_times, remaining_burst_times

#Function to calculate remaining burst time, current time and completion time
def calc_remaining_BT(i, current_time, time_quantum, remaining_burst_times, completion_times,process_duration):            
    '''
        There are 2 cases:
            -Burst time is greater than time quantum
                Current time is increased by time quantum
                Current burst time is implemented-decreased by time quantum
                                    
            -Burst time finishes within time quantum
                Current time is increased by remaining burst time
                Current burst time becomes 0
                Completion time of process is at current time
    '''
                        
    #Check if current burst time is greater than time quantum
    if remaining_burst_times[i] > time_quantum:
        #Increase current time by time quantum
        current_time += time_quantum
        #Decrease current burst time by time quantum
        remaining_burst_times[i] -= time_quantum
        #Duration of current process = time quantum
        process_duration.append(time_quantum)
                            
    #Process finishes within this time quantum    
    #Codes when current burst time is less than or equal to time quantum
    else:
        # Since remaining burst time current process is less than time quantum,
        # duration of process = remaining burst time
        process_duration.append(remaining_burst_times[i])
        #Increase current time by current burst time
        current_time += remaining_burst_times[i]
        #Update burst time to 0
        remaining_burst_times[i] = 0
        #Completion time of current process is found at current time
        completion_times[i] = current_time
 
        
    #Return updated current time, remaining burst times, completion times and process durations
    return current_time, remaining_burst_times, completion_times, process_duration   

#Function to sort completion times based on process numbers
def final_list_sorting(processes, completion_times):
    #List indices represents positions of processes
    indices = list(range(len(completion_times)))
    
    #Sort list 'indices' based on process numbers(ascending order of process numbers)
    indices.sort(key=lambda i: processes[i])
    
    #Re-arrange completion times based on sorted indices
    completion_times = [completion_times[i] for i in indices]
    
    #Updated completion times are returned
    return completion_times
    
#Function to calculate TATs and WTs
def calc_TAT_WT(processes, burst_times, arrival_times, completion_times, turn_around_times):    
    #Iterate through each process
    for i in range(len(processes)):
        #Calculate TAT of current process
        turn_around_time = completion_times[i] - arrival_times[i]
        #Store the TAT calculated in list
        turn_around_times.append(turn_around_time)
        
        #Calculate WT of current process
        waiting_time = turn_around_time - burst_times[i]
        #Store calculated WT in list
        waiting_times.append(waiting_time)

    #Calculate average waiting time  
    avg_waiting_time = sum(waiting_times) / len(processes)
        
    #Calculate avearge turn around time
    avg_turn_around_time = sum(turn_around_times) / len(processes)        
    
    #Return TATs, WTs, AWT and ATAT
    return turn_around_times, waiting_times, avg_waiting_time, avg_turn_around_time

#Function to sort all lists based on final completion times
def list_sorting_CT(processes, arrival_times, burst_times, completion_times, turn_around_times, waiting_times):
    #List indices represents positions of processes
    indices = list(range(len(completion_times)))
    
    #Sort list 'indices' based on completion times(ascending order of completion times)
    indices.sort(key=lambda i: completion_times[i])

    #Re-arrange list-Sort lists according to indices
    processes = [processes[i] for i in indices]
    arrival_times = [arrival_times[i] for i in indices] 
    burst_times = [burst_times[i] for i in indices]
    completion_times = [completion_times[i] for i in indices]
    turn_around_times = [turn_around_times[i] for i in indices]
    waiting_times = [waiting_times[i] for i in indices]
    
    #Return all sorted lists
    return processes, arrival_times, burst_times, completion_times, turn_around_times, waiting_times

#Function for user input of arrival and burst times of processes        
def user_input():
    #Inform user about options for arrival times
    print("\n\n" + "-" * 40 + " USER INPUT FOR RR " + "-" * 40)

    #Assign flag 'False' to run loop
    is_correct = False
    
    #Loop to track input of time quantum 
    while is_correct != True:            
        #Prompt user to enter time quantum
        time_quantum = input("\nEnter time quantum: ")
        #Validation of input
        time_quantum, is_correct = positive_only(time_quantum, is_correct)

    #Assign flag 'False' to run loop
    is_correct = False

    #Loop to track input of number of processes 
    while is_correct != True:            
        #Prompt user to enter number of processes    
        n = input("\nEnter number of processes: ")
        #Validation of input
        n, is_correct = positive_only(n, is_correct)
    
    #Empty lists for processes, burst time
    processes_user = []
    arrival_times_user = []
    burst_times_user = []
    
    #Iterate for number of processes
    for i in range(n):
        #Inform user about Process Number
        print(f"\nProcess Number {i + 1}")
        
        #Assign flag 'False' to run loop
        is_correct = False        

        #Loop to track input of arrival time
        while is_correct != True:            
            #Prompt user to enter arrival time    
            arrival_time = input(f"\tEnter arrival time: ")
            #Validation of input
            arrival_time, is_correct = positive_only(arrival_time, is_correct, -1)

        #Assign flag 'False' to run loop
        is_correct = False

        #Loop to track input of burst time
        while is_correct != True:            
            #Prompt user to enter burst time    
            burst_time = input(f"\tEnter burst time: ")
            #Validation of input
            burst_time, is_correct = positive_only(burst_time, is_correct)
            
        #Adding process number ,arrival time and burst time to respective lists
        processes_user.append(i + 1)
        arrival_times_user.append(arrival_time)
        burst_times_user.append(burst_time)
    
    #Lists of process numbers, arrival and burst times are returned    
    return time_quantum, processes_user, arrival_times_user, burst_times_user

#Function for input validation
def positive_only(value, is_correct, num = 0):
    #Error handling for input of another data type(string, boolean,...)
    try:
        #Verify if input is positive
        if int(value) > num:
            #Change boolean value of flag
            is_correct = True
            #Return tuple-convert input to integer data type and flag
            return int(value), is_correct
        else:
            #Error message
            print(f"ERROR: You can only input numbers greater than {num}.")
            #Return tuple-Return 0 (to avoid TypeError) and flag
            return 0, is_correct
    except ValueError:
        #Error message
        print("ERROR: You can only input INTEGER.")
        #Return tuple-Return 0 (to avoid TypeError) and flag
        return 0, is_correct

#Function to print table
def print_table(processes, arrival_times, burst_times, completion_times, waiting_times, turn_around_times):
    print("-" * 95)
    #Use of fixed columns width for better output of table
    #Output header of each columns
    print("{:^17}{:^15}{:^12}{:^17}{:^20}{:^15}".format
    ("Process Number", "Arrival Time", "Burst Time", "Completion Time", "Turn Around Time", "Waiting Time"))
    
    print("-" * 95)
    
    #Loop to iterate through each process
    for i in range(len(processes)):
        #Output times for each process
        print("{:^17}{:^15}{:^12}{:^17}{:^20}{:^15}".format
        (processes[i], arrival_times[i], burst_times[i], completion_times[i], turn_around_times[i], waiting_times[i]))

#Function to display gantt chart
def gantt_chart(final_RQ, process_duration, arrival_times, processes):
    #Inform user that gantt chart will be displayed
    print("\nGantt Chart:\n")

    #Create an empty string to store boxes and process numbers
    box_line = ""

    #Variable store process which was executed first
    first_process = final_RQ[0]

    #Find index of first process in queue in list processes
    #Iterate through processes list
    for i in range(len(processes)):
        #Verify if current item in list equal to first process
        if processes[i] == first_process:
            #Store index of first process
            first_process_idx = i
            #Terminate loop
            break

    #String to store labels for chart
    #First label is arrival time of first process
    label_line = str(arrival_times[first_process_idx])

    #Store current time
    #First value(time instance) is arrival time of first process to be executed
    time_completed = arrival_times[first_process_idx]

    # Iterate through each process in execution order to generate gantt box 
    # for each process depending on its duration
    for i in range(len(final_RQ)):
        #Calculate width of box for process
        width_box = process_duration[i] * 2

        #Create label of process
        box_label = f"P{final_RQ[i]}"
        #Create box of gantt chart
        # '.center(width_box)' ensures that the label is at center of box
        box = "| " + box_label.center(width_box) + " "
        #Add box to line to be displayed
        box_line += box

        #Calculate width of segment of one process
        # '| P1 |' is one segment
        # 3 includes "| " and " " (3 characters)
        segment_width = width_box + 3

        #Store time instance at which current process finishes
        #Add duration of process to current time instance
        time_completed += process_duration[i]
        #Calculate how many spaces to leave before writing label (depend on digits of completion time)
        space_number = segment_width - len(str(time_completed))

        #Add spacing and time to label line
        label_line += " " * space_number + str(time_completed)

    #End chart with bar by adding | at right end
    box_line += "|"
    #Display chart
    print(box_line)

    #Display labels for gantt chart
    print(label_line)

#Main program
print("-" * 30 + " Round Robin CPU algorithm " + "-" * 30)
print("\nAssuming Arrival Time = 0 for all processes")
print("\nExample of RR:\n")

#Pre-defined processes, arrival times and burst times
processes = [1, 2, 3, 4]
arrival_times = [0, 0, 0, 0]
burst_times = [5, 3, 7, 2]

#Pre-defined time quantum
time_quantum = 2

#Display time quantum
print(f"Time quantum = {time_quantum}")

#Calculation of CT, TAT and WT for pre-defined processes
completion_times, turn_around_times, waiting_times, final_RQ, process_duration = calculations(processes, burst_times, arrival_times, time_quantum)
#Calculation of TATs, WTs, AWT and ATAT for pre-defined processes
turn_around_times, waiting_times, avg_waiting_time, avg_turn_around_time = calc_TAT_WT(processes, burst_times, arrival_times, completion_times, turn_around_times)
#Sort all lists based on order of completion times
processes, arrival_times, burst_times, completion_times, turn_around_times, waiting_times = list_sorting_CT(processes, arrival_times, burst_times, completion_times, turn_around_times, waiting_times)

#Output table for pre-defined processes
print_table(processes, arrival_times, burst_times, completion_times, waiting_times, turn_around_times)

#Ouput ready queue for current table
print(f"\nReady queue: {final_RQ}")

#Output AWT and ATAT for the current processes
print(f"\nAverage Waiting Time = {avg_waiting_time:.2f}")
print(f"Average Turn Around Time = {avg_turn_around_time:.2f}")

#Output gantt chart
gantt_chart(final_RQ, process_duration, arrival_times, processes)

#User input for processes, arrival times and burst times
time_quantum, processes_user, arrival_times_user, burst_times_user = user_input()
#Calculation of CT, TAT and WT for user input processes
completion_times, turn_around_times, waiting_times, final_RQ, process_duration = calculations(processes_user, burst_times_user, arrival_times_user, time_quantum)
#Calculation of TATs, WTs, AWT and ATAT for user input processes
turn_around_times, waiting_times, avg_waiting_time, avg_turn_around_time = calc_TAT_WT(processes_user, burst_times_user, arrival_times_user, completion_times, turn_around_times)

#Sort all lists based on order of completion times
processes_user, arrival_times_user, burst_times_user, completion_times, turn_around_times, waiting_times = list_sorting_CT(processes_user, arrival_times_user, burst_times_user, completion_times, turn_around_times, waiting_times)


print("\nRR for data entered: \n")
#Display time quantum input by user
print(f"Time quantum = {time_quantum}")
    
#Output table for user input processes
print_table(processes_user, arrival_times_user, burst_times_user, completion_times, waiting_times, turn_around_times)

#Ouput ready queue for table entered by user
print(f"\nReady queue: {final_RQ}")

#Output AWT and ATAT for the user input processes
print(f"\nAverage Waiting Time = {avg_waiting_time:.2f}")
print(f"Average Turn Around Time = {avg_turn_around_time:.2f}")

#Output gantt chart for user input processes
gantt_chart(final_RQ, process_duration, arrival_times_user, processes_user)
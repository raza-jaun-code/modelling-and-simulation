#importing required libraries
import math
import pandas as pd
import random
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

# --------------------------- Graph Plot Section ---------------------------

def GanttChart_Priority(Servers):
    for key, value in Servers.items():
        # Define custom colors based on priority
        colors = ['green' if v == 1 else 'yellow' if v == 2 else 'red' for v in value[2]]

        # Create a Gantt chart using Matplotlib
        fig, ax = plt.subplots()
        for i, (customer, color) in enumerate(zip(value[4], colors)):
            ax.barh(customer, width=value[1][i] - value[0][i], left=value[0][i], height=0.5, color=color, label=f'Customer {customer}')

        # Beautify the plot
        if value[1] == []:
            plt.xticks(range(0, 10))
        else:
            max_cust_time = max(value[1]) + 1
            plt.xticks(range(0, max_cust_time, max(1, math.ceil(max_cust_time/10))))
        plt.yticks(value[4])
        plt.xlabel('Time')
        plt.ylabel('Customer ID')
        plt.title('Gantt Chart for Server ' + f"{key}")
        fig = plt.gcf()
        st.pyplot(fig)
        plt.clf()

def entVsWT(s_no,WT):
    plt.bar(s_no, WT, align='center', alpha=0.7)
    plt.xlabel('Customers')
    plt.ylabel('Wait Time')
    plt.title('Wait Time in Queue for Each Customer')
    plt.xticks(s_no)
    plt.tight_layout()
    st.pyplot()

def entVsTA(s_no,TA):
    plt.bar(s_no, TA, align='center', alpha=0.7)
    plt.xlabel('Customers')
    plt.ylabel('Turn Around Time')
    plt.title('Turn Around Time in Queue for Each Customer')
    plt.xticks(s_no)
    plt.tight_layout()
    st.pyplot()

def entVsArrival(s_no,arrival):
    plt.bar(s_no, arrival, align='center', alpha=0.7)
    plt.xlabel('Customers')
    plt.ylabel('Arrival Time')
    plt.title('Arrival Time in Queue for Each Customer')
    plt.xticks(s_no)
    plt.tight_layout()
    st.pyplot()

def entVsService(s_no,service):
    plt.bar(s_no, service, align='center', alpha=0.7)
    plt.xlabel('Customers')
    plt.ylabel('Service Time')
    plt.title('Service Time in Queue for Each Customer')
    plt.xticks(s_no)
    plt.tight_layout()
    st.pyplot()

def ServerUtilization(server_info):
    for i in range(len(server_info)):
        idleTime = server_info[i][0] / server_info[i][1]
        server_util = 1 - idleTime
        y = np.array([server_util, idleTime])
        mylabels = ["Utilized Server", "Idle time"]
        plt.pie(y, labels=mylabels, autopct='%1.1f%%')
        plt.title("Server Utilization for Server " + f"{server_info[i][2]}")
        st.pyplot()

def avg_values(int_arrival, cp, service, TA, WT, RT):
    avg_interarrival = np.sum(int_arrival)/len(cp)
    avg_service = np.sum(service)/len(cp)
    avg_TA = np.sum(TA)/len(cp)
    avg_WT = np.sum(WT)/len(cp)
    avg_RT = np.sum(RT)/len(cp)
    print("Average Inter-Arrival Time =", avg_interarrival)
    print("Average Service Time =", avg_service)
    print("Average Turn-Around Time =", avg_TA)
    print("Average Wait Time =", avg_WT)
    print("Average Response Time =", avg_RT)

# --------------------------- MGC Priority Model ---------------------------

def MGC_Priority(lembda, server_no, service_dist, normal_mean=None, normal_std=None, uniform_low=None, uniform_high=None):
    # --- Initialize required lists ---
    s_no = []
    cp = []
    cpl = [0]
    int_arrival = [0]
    arrival = []
    service = []
    TA = []
    WT = []
    RT = []
    cust_serv_no = []
    priority = []
    all_curr_end_time = []
    all_curr_priority = []
    server_info = []
    value = 0
    C_count = -1
    service_remain = 0

    # Priority constants
    a = 1
    b = 3
    A = 55
    M = 1994
    Z = [10112166]
    C = 9
    R = []

    # --- Serial numbers and cumulative probability ---
    x = 0
    while cpl[-1] < 1:
        s_no.append(x)
        value = value + (((math.exp(-lembda)) * lembda**x) / math.factorial(x))
        cp.append(float("%.6f"%value))
        cpl.append(cp[-1])
        x += 1
    cpl.pop(-1)

    # --- Inter-arrival times ---
    for i in range(len(cp)):
        ran_var = float("%.6f"%random.uniform(0,1))
        for j in range(len(cp)):
            if cpl[j] < ran_var <= cp[j]:
                int_arrival.append(j)
    arrival.append(int_arrival[0])
    for i in range(1, len(cp)):
        arrival.append(int_arrival[i] + arrival[i-1])
    int_arrival.pop(-1)

    # --- Service times ---
    if service_dist == 'Normal':
        service_times = np.random.normal(loc=normal_mean, scale=normal_std, size=len(cp))
    elif service_dist == 'Uniform':
        service_times = np.random.uniform(low=uniform_low, high=uniform_high, size=len(cp))
    else:  # Default exponential-like service
        service_times = [-math.log(random.uniform(0,1))*normal_mean for _ in range(len(cp))]

    service = [max(1, round(s)) for s in service_times]

    # --- Generate priorities ---
    for i in range(len(cp)):
        r = (A*Z[i] + C) % M
        R.append(r)
        Z.append(r)
        Priority = round(((b-a)*R[i])/M + a)
        priority.append(Priority)
    Z.pop()

    # --- Initialize servers ---
    S = []
    E = []
    Servers = {}
    for i in range(1, server_no+1):
        Servers[i] = [[0], [0], [0], [], []]  # [StartTimes, EndTimes, Priority, PendingQueue, CustomerIDs]

    # --- Customer assignment to servers based on priority ---
    for i in range(len(arrival)):
        for key, value in Servers.items():
            # If server is free
            if arrival[i] >= value[1][-1]:
                C_count += 1
                cust_serv_no.append(key)
                value[0].append(arrival[i])
                value[1].append(arrival[i] + service[i])
                value[2].append(priority[i])
                value[4].append(i+1)
                break
            # Keep track of minimum end and priority
            all_curr_end_time.append(value[1][-1])
            all_curr_priority.append(value[2][-1])
        # Handle queued customers based on priority
        if i > C_count:
            min_end = min(all_curr_end_time)
            min_priority = min(all_curr_priority)
            for key, value in Servers.items():
                if value[1][-1] == min_end and value[2][-1] == min_priority:
                    if min_priority > priority[i] or min_priority == priority[i]:
                        value[3].append([priority[i], i+1, service[i]])
                        value[3].sort(key=lambda x: x[0], reverse=True)
                    else:
                        service_left = value[1][-1] - arrival[i]
                        value[3].append([value[2][-1], value[4][-1], service_left])
                        value[3].sort(key=lambda x: x[0], reverse=True)
                    # Schedule pending queue
                    curr_end = value[1][-1]
                    for j in range(len(value[3])):
                        value[0].append(curr_end)
                        value[1].append(curr_end + value[3][j][2])
                        value[2].append(value[3][j][0])
                        value[4].append(value[3][j][1])
                        curr_end += value[3][j][2]
                    value[3].clear()
                    break
        all_curr_end_time.clear()
        all_curr_priority.clear()

    # --- Calculate server utilization ---
    all_last_end = []
    for key, value in Servers.items():
        value[0].pop(0)
        value[1].pop(0)
        value[2].pop(0)
        if value[1] != []:
            all_last_end.append(value[1][-1])
    max_end = max(all_last_end)
    for key, value in Servers.items():
        if value[0] == []:
            idle_time = max_end
        else:
            idle_time = value[0][0]
            for i in range(len(value[0])-1):
                if value[1][i] < value[0][i+1]:
                    idle_time += value[0][i+1] - value[1][i]
        server_info.append([idle_time, max_end, key])

    # --- Calculate TA, WT, RT, S, E for each customer ---
    # Initialize lists with None values
    S = [None] * len(cp)
    E = [None] * len(cp)
    TA = [None] * len(cp)
    WT = [None] * len(cp)
    RT = [None] * len(cp)
    
    # For each customer, find their FIRST occurrence in any server
    for i in range(len(cp)):
        idx = i + 1  # Customer ID (1-indexed)
        for key, value in Servers.items():
            if idx in value[4]:
                # Find the FIRST occurrence of this customer
                ind = value[4].index(idx)
                S[i] = value[0][ind]
                E[i] = value[1][ind]
                RT[i] = value[0][ind] - arrival[i]
                
                # For TA and WT, we need to sum up all service segments for this customer
                total_service_time = 0
                for j, cust_id in enumerate(value[4]):
                    if cust_id == idx:
                        total_service_time += (value[1][j] - value[0][j])
                
                # Find last occurrence for final end time
                last_ind = len(value[4]) - 1 - value[4][::-1].index(idx)
                E[i] = value[1][last_ind]
                
                TA[i] = E[i] - arrival[i]
                WT[i] = TA[i] - service[i]
                break

    # --- Generate dataframe ---
    result = [cp, cpl, int_arrival, arrival, service, S, E, priority, TA, WT, RT]
    df = pd.DataFrame(result, index=["CP","CPL","Inter-arrival","Arrival","Service","Start","End","Priority","TurnAround","WaitTime","ResponseTime"])
    df = df.transpose()
    df.index = df.index + 1
    pd.set_option('display.max_columns', None)

    for key, value in Servers.items():
        value[4] = [x for x in value[4]]  # Customer IDs
        print(f"Server: {key}")
        for nested in value:
            print(" ", nested)

    return df, int_arrival, cp, service, TA, WT, RT, Servers, s_no, arrival, server_info

### Example testing
# df, int_arrival, cp, service, TA, WT, RT, Servers, s_no, arrival, server_info = MGC_Priority(1.58, 2, 'Normal', normal_mean=3, normal_std=1)
# print(df)
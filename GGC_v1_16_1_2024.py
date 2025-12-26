import math
import pandas as pd
import random
import numpy as np
from scipy.stats import gengamma
from scipy.stats import norm
import matplotlib.pyplot as plt
import streamlit as st

# -------------------------
# Graph Plot Section (Updated)
# -------------------------

def GanttChart(Servers):
    for server_id, data in Servers.items():
        starts = data["start"]
        ends = data["end"]
        customers = data["cust"]

        if not customers:
            continue

        fig_height = max(2, len(customers)*0.5)
        fig, ax = plt.subplots(figsize=(10, fig_height))

        y_positions = np.arange(len(customers))

        for i, cust in enumerate(customers):
            width = ends[i] - starts[i]
            ax.barh(y=y_positions[i], width=width, left=starts[i], height=0.4, align='center')
            ax.text(starts[i]+max(0.1, width*0.02), y_positions[i], f'Cust {cust}',
                    va='center', fontsize=min(10, 200//len(customers)))

        max_time = max(ends) if ends else 1
        step = max(1, int(max_time // 10))
        ax.set_xticks(range(0, int(max_time)+step, step))

        ax.set_xlabel("Time", fontsize=10)
        ax.set_ylabel("Customer ID", fontsize=10)
        ax.set_title(f"Gantt Chart - Server {server_id}", fontsize=min(14, 20-len(customers)//2))
        ax.set_yticks(y_positions)
        ax.set_yticklabels([str(c) for c in customers])
        ax.grid(axis='x', linestyle='--', alpha=0.3)

        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

def entVsWT(s_no, WT):
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.bar(s_no, WT, align='center', alpha=0.7)
    ax.set_xlabel('Customers', fontsize=10)
    ax.set_ylabel('Wait Time', fontsize=10)
    ax.set_title('Wait Time in Queue', fontsize=12)
    ax.set_xticks(s_no)
    ax.set_xticklabels([str(x) for x in s_no], rotation=45, ha='right', fontsize=min(10, 200//len(s_no)))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def entVsTA(s_no, TA):
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.bar(s_no, TA, align='center', alpha=0.7)
    ax.set_xlabel('Customers', fontsize=10)
    ax.set_ylabel('Turn Around Time', fontsize=10)
    ax.set_title('Turn Around Time in Queue', fontsize=12)
    ax.set_xticks(s_no)
    ax.set_xticklabels([str(x) for x in s_no], rotation=45, ha='right', fontsize=min(10, 200//len(s_no)))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def entVsArrival(s_no, arrival):
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.bar(s_no, arrival, align='center', alpha=0.7)
    ax.set_xlabel('Customers', fontsize=10)
    ax.set_ylabel('Arrival Time', fontsize=10)
    ax.set_title('Arrival Time in Queue', fontsize=12)
    ax.set_xticks(s_no)
    ax.set_xticklabels([str(x) for x in s_no], rotation=45, ha='right', fontsize=min(10, 200//len(s_no)))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def entVsService(s_no, service):
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.bar(s_no, service, align='center', alpha=0.7)
    ax.set_xlabel('Customers', fontsize=10)
    ax.set_ylabel('Service Time', fontsize=10)
    ax.set_title('Service Time in Queue', fontsize=12)
    ax.set_xticks(s_no)
    ax.set_xticklabels([str(x) for x in s_no], rotation=45, ha='right', fontsize=min(10, 200//len(s_no)))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def ServerUtilization(server_info):
    for info in server_info:
        idleTime = info[0]/info[1] if info[1]>0 else 0
        server_util = 1 - idleTime
        y = np.array([server_util, idleTime])
        mylabels = ["Utilized Server", "Idle time"]

        fig, ax = plt.subplots(figsize=(5,5))
        ax.pie(y, labels=mylabels, autopct='%1.1f%%')
        ax.set_title(f"Server Utilization - Server {info[2]}", fontsize=12)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

def serverUtilizationProportion(Servers, service):
    total_service_time = sum(service) if service else 0.0
    server_times = []
    server_labels = []
    for sid, val in Servers.items():
        starts = val['start']
        ends = val['end']
        duration = sum([(ends[i]-starts[i]) for i in range(len(starts))])
        server_times.append(duration)
        server_labels.append(f"Server {sid}")

    denom = total_service_time if total_service_time>0 else sum(server_times)
    if denom==0:
        fig, ax = plt.subplots(figsize=(5,5))
        ax.text(0.5,0.5,"No service time data", ha='center', va='center')
        ax.axis('off')
        st.pyplot(fig)
        plt.close(fig)
        return

    percentages = [(t/denom)*100.0 for t in server_times]
    fig, ax = plt.subplots(figsize=(6,6))
    ax.pie(percentages, labels=server_labels, autopct='%1.1f%%', startangle=90)
    ax.set_title("Server Proportion of Total Service Time", fontsize=12)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def avg_values(int_arrival, cp, service, TA, WT, RT):
    avg_interarrival = (np.sum(int_arrival))/len(cp) if len(cp)>0 else 0
    avg_service = (np.sum(service))/len(cp) if len(cp)>0 else 0
    avg_TA = (np.sum(TA))/len(cp) if len(cp)>0 else 0
    avg_WT = (np.sum(WT))/len(cp) if len(cp)>0 else 0
    avg_RT = (np.sum(RT))/len(cp) if len(cp)>0 else 0
    return avg_interarrival, avg_service, avg_TA, avg_WT, avg_RT

# -------------------------
# GGC: G/G/C Simulation
# -------------------------

def GGC(arrival_dist='Normal', arrival_mean=5, arrival_std=2,
        service_dist='Normal', service_mean=5, service_std=2,
        service_low=1, service_high=10, n_customers=10, server_no=2):

    int_arrival = []
    if arrival_dist=='Normal':
        int_arrival=[max(0,int(round(random.gauss(arrival_mean,arrival_std)))) for _ in range(n_customers)]
    elif arrival_dist=='Uniform':
        int_arrival=[int(round(random.uniform(arrival_mean,arrival_std))) for _ in range(n_customers)]
    if len(int_arrival)>=1:
        int_arrival[0]=0

    arrival=[]
    running=0
    for ia in int_arrival:
        running+=ia
        arrival.append(running)
    if len(arrival)>=1:
        arrival[0]=0

    service=[]
    if service_dist=='Normal':
        service=[max(1,int(round(random.gauss(service_mean,service_std)))) for _ in range(n_customers)]
    elif service_dist=='Uniform':
        service=[int(round(random.uniform(service_low,service_high))) for _ in range(n_customers)]

    Servers={i+1:{'start':[0],'end':[0],'cust':[]} for i in range(server_no)}
    S=[]
    E=[]
    cust_serv_no=[]

    for i in range(n_customers):
        assigned=False
        for key,val in Servers.items():
            if arrival[i]>=val['end'][-1]:
                val['cust'].append(i+1)
                val['start'].append(arrival[i])
                val['end'].append(arrival[i]+service[i])
                S.append(arrival[i])
                E.append(arrival[i]+service[i])
                cust_serv_no.append(key)
                assigned=True
                break
        if not assigned:
            earliest_end=min([val['end'][-1] for val in Servers.values()])
            for key,val in Servers.items():
                if val['end'][-1]==earliest_end:
                    val['cust'].append(i+1)
                    val['start'].append(earliest_end)
                    val['end'].append(earliest_end+service[i])
                    S.append(earliest_end)
                    E.append(earliest_end+service[i])
                    cust_serv_no.append(key)
                    break

    for val in Servers.values():
        if len(val['start'])>0 and val['start'][0]==0:
            val['start'].pop(0)
        if len(val['end'])>0 and val['end'][0]==0:
            val['end'].pop(0)

    all_last_end=[max(val['end']) for val in Servers.values() if val['end']]
    max_end=max(all_last_end) if all_last_end else 0
    server_info=[]
    for key,val in Servers.items():
        idle_time=0
        if len(val['start'])>0:
            idle_time=val['start'][0]
            for idx in range(len(val['start'])-1):
                gap=val['start'][idx+1]-val['end'][idx]
                idle_time+=max(0,gap)
        else:
            idle_time=max_end
        server_info.append([idle_time,max_end if max_end>0 else 1,key])

    TA=[E[i]-arrival[i] for i in range(n_customers)]
    WT=[TA[i]-service[i] for i in range(n_customers)]
    RT=[S[i]-arrival[i] for i in range(n_customers)]

    df=pd.DataFrame({
        'Inter-arrival':int_arrival,
        'Arrival':arrival,
        'Service':service,
        'Start':S,
        'End':E,
        'Server No':cust_serv_no,
        'TurnAround':TA,
        'WaitTime':WT,
        'ResponseTime':RT
    }, index=range(1,n_customers+1))

    return df,int_arrival,arrival,service,TA,WT,RT,Servers,server_info
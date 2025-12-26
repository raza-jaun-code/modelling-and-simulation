import streamlit as st
from MMC_v1_15_1_2024 import MMC,GanttChart,entVsWT,entVsTA,entVsArrival,entVsService,ServerUtilization,avg_values,ServerUtilizationProportion_MMC
from MGC_v1_16_1_2024 import MGC
from GMC_v1_22_1_2024 import GMC
from GGC_v1_16_1_2024 import GGC,GanttChart as GC,serverUtilizationProportion
from MMC_Priority_v1_16_1_2024 import MMC_Priority,GanttChart_Priority
from QueueingMMC import MMC_Queueing
from QueueingMGC import MGC_Queueing
from QueueingGGC import GGC_Queueing
from MGC_Priority_v1 import MGC_Priority, GanttChart_Priority as GanttChart_MGC_Priority
from convert import convert_to_rate

def main():
    st.title('Simulation Project')

     # Create a sidebar for navigation
    page = st.sidebar.selectbox('Select Function', ['Pediatric Consultant Simulation (Project)','MMC Simulation', 'MGC Simulation','GGC Simulation','MMC Queueing Model','MGC Queueing Model','GGC Queueing Model'])

    if page == 'MMC Simulation':
        st.subheader('M/M/C Simulation')
        # Take user inputs for MMC function
        lembda = st.number_input('Enter Lambda (Arrival Rate):', min_value=0.01, step=0.01, format='%f', value=1.0)
        meu = st.number_input('Enter Meu (Service Rate):', min_value=0.01, step=0.01, format='%f', value=1.0)
        server_no = st.number_input('Enter Number of Servers:', min_value=1, step=1, value=1)

        # Display MMC function results
        if st.button('Run M/M/C'):
            df,int_arrival,cp,service,TA,WT,RT,Servers,s_no,arrival,server_info= MMC(lembda, meu, server_no)
            avg_interarrival,avg_service,avg_TA,avg_WT,avg_RT=avg_values(int_arrival,cp,service,TA,WT,RT)
            st.subheader('Simulation Table:')
            st.dataframe(df.style.format("{:.6}"))
            st.subheader('Average Information:')
            st.write(avg_interarrival)
            st.write(avg_service)
            st.write(avg_TA)
            st.write(avg_WT)
            st.write(avg_RT)

            # Display plot results
            st.set_option('deprecation.showPyplotGlobalUse', False)
            GanttChart(Servers)
            entVsWT(s_no,WT)
            entVsTA(s_no,TA)
            entVsArrival(s_no,arrival)
            entVsService(s_no,service)
            ServerUtilization(server_info)
            ServerUtilizationProportion_MMC(Servers, service)

    elif page == 'Pediatric Consultant Simulation (Project)':
        st.subheader('Pediatric Consultant Simulation (Project) / MMC')
        st.subheader("Group 11")
        st.subheader("Team Members : Aarij Farhan - Raza Jaun - Ahshan Khan - Moazzam Ali - Rayyan Sohail - Preet Kumar")
        # Take user inputs for MMC function
        lembda = st.number_input('Enter Lambda (Arrival Rate):', min_value=0.01, step=0.01, format='%f', value=0.1610)
        meu = st.number_input('Enter Meu (Service Rate):', min_value=0.01, step=0.01, format='%f', value=0.1614)
        server_no = st.number_input('Enter Number of Servers:', min_value=1, step=1, value=1)

        # Display MMC function results
        if st.button('Run M/M/C'):
            df,int_arrival,cp,service,TA,WT,RT,Servers,s_no,arrival,server_info= MMC(lembda, meu, server_no)
            avg_interarrival,avg_service,avg_TA,avg_WT,avg_RT=avg_values(int_arrival,cp,service,TA,WT,RT)
            st.subheader('Simulation Table:')
            st.dataframe(df.style.format("{:.6}"))
            st.subheader('Average Information:')
            st.write(avg_interarrival)
            st.write(avg_service)
            st.write(avg_TA)
            st.write(avg_WT)
            st.write(avg_RT)

            # Display plot results
            st.set_option('deprecation.showPyplotGlobalUse', False)
            GanttChart(Servers)
            entVsWT(s_no,WT)
            entVsTA(s_no,TA)
            entVsArrival(s_no,arrival)
            entVsService(s_no,service)
            ServerUtilization(server_info)
            ServerUtilizationProportion_MMC(Servers, service)

    elif page == 'MGC Simulation':
        st.subheader('M/G/C Simulation')
        
        # Take user inputs for MGC function
        lembda = st.number_input('Enter Lambda (Arrival Rate):', min_value=0.01, step=0.01, format='%f', value=1.0)
        server_no = st.number_input('Enter Number of Servers:', min_value=1, step=1, value=1)
        
        # Let user choose distribution for service time
        service_dist = st.selectbox('Select Service Time Distribution:', ['Normal', 'Uniform'])
        
        # Optional: Parameters for the distribution
        if service_dist == 'Normal':
            normal_mean = st.number_input('Normal Mean:', min_value=0.01, value=5.0)
            normal_std = st.number_input('Normal Std Dev:', min_value=0.01, value=2.0)
        else:
            uniform_low = st.number_input('Uniform Min Value:', min_value=0.01, value=1.0)
            uniform_high = st.number_input('Uniform Max Value:', min_value=0.01, value=10.0)
        
        if st.button('Run M/G/C'):
            df,int_arrival,cp,service,TA,WT,RT,Servers,s_no,arrival,server_info = MGC(
                lembda, server_no, service_dist,
                normal_mean if service_dist=='Normal' else None,
                normal_std if service_dist=='Normal' else None,
                uniform_low if service_dist=='Uniform' else None,
                uniform_high if service_dist=='Uniform' else None
            )
            avg_interarrival,avg_service,avg_TA,avg_WT,avg_RT=avg_values(int_arrival,cp,service,TA,WT,RT)
            st.subheader('Simulation Table:')
            st.dataframe(df.style.format("{:.6}"))
            st.subheader('Average Information:')
            st.write(avg_interarrival)
            st.write(avg_service)
            st.write(avg_TA)
            st.write(avg_WT)
            st.write(avg_RT)

            # Display plot results
            st.set_option('deprecation.showPyplotGlobalUse', False)
            GanttChart(Servers)
            entVsWT(s_no,WT)
            entVsTA(s_no,TA)
            entVsArrival(s_no,arrival)
            entVsService(s_no,service)
            ServerUtilization(server_info)
            ServerUtilizationProportion_MMC(Servers, service)

    # if page == 'GMC':
    #     st.subheader('G/M/C Simulation')
    #     # Take user inputs for GMC function
    #     lembda = st.number_input('Enter Lambda (Arrival Rate):', min_value=0.01, step=0.01, format='%f', value=1.0)
    #     meu = st.number_input('Enter Meu (Service Rate):', min_value=0.01, step=0.01, format='%f', value=1.0)
    #     sigma = st.number_input('Enter Sigma:', min_value=0.01, step=0.01, format='%f', value=1.0)
    #     server_no = st.number_input('Enter Number of Servers:', min_value=1, step=1, value=1)

    #     # Display GMC function results
    #     if st.button('Run G/M/C'):
    #         df,int_arrival,cp,service,TA,WT,RT,Servers,s_no,arrival,server_info= GMC(lembda,meu,sigma,server_no)
    #         avg_interarrival,avg_service,avg_TA,avg_WT,avg_RT=avg_values(int_arrival,cp,service,TA,WT,RT)
    #         st.subheader('Simulation Table:')
    #         st.dataframe(df.style.format("{:.6}"))
    #         st.subheader('Average Information:')
    #         st.write(avg_interarrival)
    #         st.write(avg_service)
    #         st.write(avg_TA)
    #         st.write(avg_WT)
    #         st.write(avg_RT)

    #         # Display plot results
    #         st.set_option('deprecation.showPyplotGlobalUse', False)
    #         GanttChart(Servers)
    #         entVsWT(s_no,WT)
    #         entVsTA(s_no,TA)
    #         entVsArrival(s_no,arrival)
    #         entVsService(s_no,service)
    #         ServerUtilization(server_info)
    
    elif page == 'GGC Simulation':
        st.subheader('G/G/C Simulation')
        
        # Number of customers and servers
        server_no = st.number_input('Number of Servers:', min_value=1, step=1, value=2)
        
        # Arrival distribution selection
        arrival_dist = st.selectbox('Select Arrival Distribution:', ['Normal', 'Uniform'])
        if arrival_dist == 'Normal':
            arrival_mean = st.number_input('Arrival Mean:', min_value=0.01, value=5.0)
            arrival_std = st.number_input('Arrival Std Dev:', min_value=0.01, value=2.0)
        else:
            arrival_low = st.number_input('Arrival Min Value:', min_value=0.01, value=1.0)
            arrival_high = st.number_input('Arrival Max Value:', min_value=0.01, value=10.0)
        
        # Service distribution selection
        service_dist = st.selectbox('Select Service Distribution:', ['Normal', 'Uniform'])
        if service_dist == 'Normal':
            service_mean = st.number_input('Service Mean:', min_value=0.01, value=5.0)
            service_std = st.number_input('Service Std Dev:', min_value=0.01, value=2.0)
        else:
            service_low = st.number_input('Service Min Value:', min_value=0.01, value=1.0)
            service_high = st.number_input('Service Max Value:', min_value=0.01, value=10.0)
        
        n_customers = st.number_input('Number of Customers:', min_value=1, step=1, value=10)
        if st.button('Run G/G/C'):
            # Call the GGC function with proper parameters
            df, int_arrival, arrival, service, TA, WT, RT, Servers, server_info = GGC(
                arrival_dist=arrival_dist,
                arrival_mean=arrival_mean if arrival_dist=='Normal' else arrival_low,
                arrival_std=arrival_std if arrival_dist=='Normal' else arrival_high,
                service_dist=service_dist,
                service_mean=service_mean if service_dist=='Normal' else service_low,
                service_std=service_std if service_dist=='Normal' else service_high,
                service_low=service_low if service_dist=='Uniform' else None,
                service_high=service_high if service_dist=='Uniform' else None,
                n_customers=n_customers,
                server_no=server_no
            )
            
            # Compute averages
            avg_interarrival, avg_service, avg_TA, avg_WT, avg_RT = avg_values(int_arrival, list(range(1, n_customers+1)), service, TA, WT, RT)
            
            st.subheader('Simulation Table:')
            st.dataframe(df.style.format("{:.2f}"))
            
            st.subheader('Average Information:')
            st.write("Avg Inter-Arrival Time:", avg_interarrival)
            st.write("Avg Service Time:", avg_service)
            st.write("Avg Turn-Around Time:", avg_TA)
            st.write("Avg Wait Time:", avg_WT)
            st.write("Avg Response Time:", avg_RT)
            
            # Display plots
            st.set_option('deprecation.showPyplotGlobalUse', False)
            GC(Servers)
            entVsWT(list(range(1, n_customers+1)), WT)
            entVsTA(list(range(1, n_customers+1)), TA)
            entVsArrival(list(range(1, n_customers+1)), arrival)
            entVsService(list(range(1, n_customers+1)), service)
            ServerUtilization(server_info)
            serverUtilizationProportion(Servers, service)

    # elif page == 'MMC with Priority':
    #     st.subheader('M/M/C with Priority Simulation')
    #     # Take user inputs for MMC with Priority function
    #     lembda = st.number_input('Enter Lambda (Arrival Rate):', min_value=0.01, step=0.01, format='%f', value=1.0)
    #     meu = st.number_input('Enter Meu (Service Rate):', min_value=0.01, step=0.01, format='%f', value=1.0)
    #     server_no = st.number_input('Enter Number of Servers:', min_value=1, step=1, value=1)

    #     # Display MMC with Priority function results
    #     if st.button('Run M/M/C with Priority'):
    #         df,int_arrival,cp,service,TA,WT,RT,Servers,s_no,arrival,server_info= MMC_Priority(lembda, meu, server_no)
    #         avg_interarrival,avg_service,avg_TA,avg_WT,avg_RT=avg_values(int_arrival,cp,service,TA,WT,RT)
    #         st.subheader('Simulation Table:')
    #         st.dataframe(df.style.format("{:.6}"))
    #         st.subheader('Average Information:')
    #         st.write(avg_interarrival)
    #         st.write(avg_service)
    #         st.write(avg_TA)
    #         st.write(avg_WT)
    #         st.write(avg_RT)

    #         # Display plot results
    #         st.set_option('deprecation.showPyplotGlobalUse', False)
    #         GanttChart_Priority(Servers)
    #         entVsWT(s_no,WT)
    #         entVsTA(s_no,TA)
    #         entVsArrival(s_no,arrival)
    #         entVsService(s_no,service)
    #         ServerUtilization(server_info)
    #         ServerUtilizationProportion_MMC(Servers, service)

    # elif page == 'MGC with Priority':
    #     st.subheader('M/G/C with Priority Simulation')
        
    #     # Take user inputs
    #     lembda = st.number_input('Enter Lambda (Arrival Rate):', min_value=0.01, step=0.01, format='%f', value=1.0)
    #     server_no = st.number_input('Enter Number of Servers:', min_value=1, step=1, value=1)
        
    #     # Choose distribution for service time
    #     service_dist = st.selectbox('Select Service Time Distribution:', ['Normal', 'Uniform'])
        
    #     if service_dist == 'Normal':
    #         normal_mean = st.number_input('Normal Mean:', min_value=0.01, value=5.0)
    #         normal_std = st.number_input('Normal Std Dev:', min_value=0.01, value=2.0)
    #     else:
    #         uniform_low = st.number_input('Uniform Min Value:', min_value=0.01, value=1.0)
    #         uniform_high = st.number_input('Uniform Max Value:', min_value=0.01, value=10.0)
        
    #     if st.button('Run M/G/C with Priority'):
    #         df,int_arrival,cp,service,TA,WT,RT,Servers,s_no,arrival,server_info = MGC_Priority(
    #             lembda, server_no, service_dist,
    #             normal_mean if service_dist=='Normal' else None,
    #             normal_std if service_dist=='Normal' else None,
    #             uniform_low if service_dist=='Uniform' else None,
    #             uniform_high if service_dist=='Uniform' else None
    #         )
            
    #         # Compute averages
    #         avg_interarrival, avg_service, avg_TA, avg_WT, avg_RT = avg_values(int_arrival, cp, service, TA, WT, RT)
            
    #         st.subheader('Simulation Table:')
    #         st.dataframe(df.style.format("{:.6}"))
            
    #         st.subheader('Average Information:')
    #         st.write(avg_interarrival)
    #         st.write(avg_service)
    #         st.write(avg_TA)
    #         st.write(avg_WT)
    #         st.write(avg_RT)
            
    #         # Display plots
    #         st.set_option('deprecation.showPyplotGlobalUse', False)
    #         GanttChart_MGC_Priority(Servers)
    #         entVsWT(s_no,WT)
    #         entVsTA(s_no,TA)
    #         entVsArrival(s_no,arrival)
    #         entVsService(s_no,service)
    #         ServerUtilization(server_info)
    #         ServerUtilizationProportion_MMC(Servers, service)

    # -------------------------------
#  M/M/C  Queueing  Page
# -------------------------------
    elif page == 'MMC Queueing Model':
        st.subheader('M/M/C Queueing')

        # Arrival input
        mode = st.radio("Enter arrival as:", ["Rate", "Mean"], key="mmc_arr_mode")
        unit = st.radio("Arrival time unit:", ["Min", "Hour", "Day"], key="mmc_arr_unit")
        A = st.number_input("Arrival value:", min_value=0.0001, key="mmc_arr_value")

        # Service input
        mode_s = st.radio("Enter service as:", ["Rate", "Mean"], key="mmc_srv_mode")
        unit_s = st.radio("Service time unit:", ["Min", "Hour", "Day"], key="mmc_srv_unit")
        S = st.number_input("Service value:", min_value=0.0001, key="mmc_srv_value")

        # Servers
        c = st.number_input("Servers (c):", min_value=1, step=1, key="mmc_servers")

        if st.button("Run M/M/C"):
            try:
                λ = convert_to_rate(A, mode, unit)
                μ = convert_to_rate(S, mode_s, unit_s)

                Lq, Wq, Ws, Ls, P0 = MMC_Queueing(λ, μ, c)

                st.write("Wait in Queue (Wq):", Wq)
                st.write("Wait in System (Ws):", Ws)
                st.write("Idle Probability (P0):", P0)
                st.write("Queue Length (Lq):", Lq)
                st.write("System Length (Ls):", Ls)

            except Exception as e:
                st.error(e)



# -------------------------------
#  M/G/C  Queueing  Page
# -------------------------------
    elif page == 'MGC Queueing Model':
        st.subheader('M/G/C Queueing')

        # Arrival input
        mode = st.radio("Enter arrival as:", ["Rate", "Mean"], key="mgc_arr_mode")
        unit = st.radio("Arrival time unit:", ["Min", "Hour", "Day"], key="mgc_arr_unit")
        A = st.number_input("Arrival value:", min_value=0.0001, key="mgc_arr_value")

        # Service input
        mode_s = st.radio("Enter service as:", ["Rate", "Mean"], key="mgc_srv_mode")
        unit_s = st.radio("Service time unit:", ["Min", "Hour", "Day"], key="mgc_srv_unit")
        S = st.number_input("Service value:", min_value=0.0001, key="mgc_srv_value")

        # Variance
        ServiceVariance = st.number_input("Service Variance:", min_value=0.0001, key="mgc_svar")

        # Servers
        c = st.number_input("Servers (c):", min_value=1, step=1, key="mgc_servers")

        if st.button("Run M/G/C"):
            try:
                λ = convert_to_rate(A, mode, unit)
                μ = convert_to_rate(S, mode_s, unit_s)

                Lq, Wq, Ws, Ls, P0 = MGC_Queueing(λ, μ, c, ServiceVariance)

                st.write("Wait in Queue (Wq):", Wq)
                st.write("Wait in System (Ws):", Ws)
                st.write("Idle Probability (P0):", P0)
                st.write("Queue Length (Lq):", Lq)
                st.write("System Length (Ls):", Ls)

            except Exception as e:
                st.error(e)



# -------------------------------
#  G/G/C  Queueing  Page
# -------------------------------
    elif page == 'GGC Queueing Model':
        st.subheader('G/G/C Queueing')

        # Arrival input
        mode = st.radio("Enter arrival as:", ["Rate", "Mean"], key="ggc_arr_mode")
        unit = st.radio("Arrival time unit:", ["Min", "Hour", "Day"], key="ggc_arr_unit")
        A = st.number_input("Arrival value:", min_value=0.0001, key="ggc_arr_value")

        # Service input
        mode_s = st.radio("Enter service as:", ["Rate", "Mean"], key="ggc_srv_mode")
        unit_s = st.radio("Service time unit:", ["Min", "Hour", "Day"], key="ggc_srv_unit")
        S = st.number_input("Service value:", min_value=0.0001, key="ggc_srv_value")

        # Variances
        ArrivalVariance = st.number_input("Arrival Variance:", min_value=0.0001, key="ggc_avar")
        ServiceVariance = st.number_input("Service Variance:", min_value=0.0001, key="ggc_svar")

        # Servers
        c = st.number_input("Servers (c):", min_value=1, step=1, key="ggc_servers")

        if st.button("Run G/G/C"):
            try:
                λ = convert_to_rate(A, mode, unit)
                μ = convert_to_rate(S, mode_s, unit_s)

                Lq, Wq, Ws, Ls, P0 = GGC_Queueing(λ, μ, c, ArrivalVariance, ServiceVariance)

                st.write("Wait in Queue (Wq):", Wq)
                st.write("Wait in System (Ws):", Ws)
                st.write("Idle Probability (P0):", P0)
                st.write("Queue Length (Lq):", Lq)
                st.write("System Length (Ls):", Ls)

            except Exception as e:
                st.error(e)

    
if __name__ == '__main__':
    main()

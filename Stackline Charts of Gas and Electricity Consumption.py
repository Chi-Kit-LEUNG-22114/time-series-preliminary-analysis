import os 
import csv
import json
import pandas as pd
import numpy as np
import math
import matplotlib.pyplot as plt
import matplotlib.dates as dates
import datetime
from matplotlib.ticker import AutoMinorLocator, MultipleLocator
import seaborn as sns
from datetime import datetime, timedelta
#from matplotlib.ticker import FuncFormatter
import matplotlib.ticker as ticker


"""
Mon =  n_30mins | n_hr
Jan =   1488    | 744
Feb =   1344    | 672
Mar =   1488    | 744
Apr =   1440    | 720
May =   1488    | 744
Jun =   1440    | 720
"""



delta = 48          #30 mins interval
delta = 24          #hourly interval

cut_off_index = [1488, 1344, 1488, 1440, 1488, 1440]        #30 mins interval for 1-d array
cut_off_index = [744, 672, 744, 720, 744, 720]              #hourly interval for 1-d array



#hourly data (sum by 30mins interval data ft filled missing data)
#6*23 (DP stype) or Daily*6 lines (month) or 
#Define Peak (above average), get which hour is above average, get its freq
#Be advice for per captia
#Weekday and Weekend seperate
#Frequency count "which hours use the most electrcity (4 peaks)"

class data_manupulation():

    @staticmethod
    def append_all_data(data:dict):                 #append all the 30mins data into 1d-array 
        overall = []

        for day in data.keys():
            daily_reading = data[day]["data"].copy()
            daily_reading.pop(-1)
            daily_rt = []
            for _, rt in daily_reading:
                daily_rt.append(rt)
            
            overall.extend(daily_rt)
        
        print("appened_all_data")
        return overall

    @staticmethod
    def thirty_to_hourly(data:list):                #sum 30mins data into hourly data, 1d-array 
        hourly_data = []

        for i in range(0, len(data), 2):
            hourly = data[i] + data[i+1]

            hourly_data.append(hourly)
        
        return hourly_data
    

    @staticmethod               #add to day to daily
    def cut_into_monthly(data:list, cutoff_ref:list):       #cut the 1d-array into monthly 1d-array 
        output = []

        start_pos = 0
        end_pos = cutoff_ref[0]

        for count, pos in enumerate(cutoff_ref):
            #print(start_pos, end_pos)

            captured_row = data[start_pos: end_pos]
            #print(captured_row)
            output.append(captured_row)

            if(count+1 == len(cutoff_ref)):
                break

            else:
                start_pos += cutoff_ref[count]
                end_pos += cutoff_ref[count+1]
                


        return output
    
    @staticmethod
    def hourly_ft_monthly_length(data:list):                #cut the monthly 1d-array into daily and aggerate back to hourly average per month (overall 1d-array)
        output = []
        for monthly_data in data:
            daily_matrix = [monthly_data[i:i+24] for i in range(0, len(monthly_data), 24)]

            daily_matrix = np.array(daily_matrix)

            avg_by_hour = list(np.mean(daily_matrix, axis=0))

            output.extend(avg_by_hour)

        return output
            




    @staticmethod
    def overall_avg_sd(data:list):                  #get the overall 1d-array's mean and sd     *use data from thirty_to_hourly()
        avg = np.mean(data)
        sd = np.std(data, ddof=1)

        return avg, sd


    @staticmethod
    def monthly_avg_sd(data:list, cutoff_ref:list):              #get the overall 1d-array's mean and sd     *use data from cut_into_monthly()
        output = []

        start_pos = 0
        end_pos = cutoff_ref[0]

        for count, pos in enumerate(cutoff_ref):
            #print(start_pos, end_pos)

            captured_row = data[start_pos: end_pos]
            #print(captured_row)
            output.append(captured_row)

            if(count+1 == len(cutoff_ref)):
                break

            else:
                start_pos += cutoff_ref[count]
                end_pos += cutoff_ref[count+1]
            

        
        
        avg_list = []
        sd_list = []
        for i in output:
            avg = np.mean(i)
            sd = np.std(i, ddof=1)

            avg_list.append(avg)
            sd_list.append(sd)

        return avg_list, sd_list











files = os.listdir("")

fig, axs = plt.subplots(7, 1, figsize=(25, 25))

count = 0

for file in files:
    if("" in file):
        
        print(count, file)



        """
        Electricity
        """
        try:
            #read file
            with open(f"\\{file}", "r") as f:
                data = json.load(f)


            #data manupulation 
            appended = data_manupulation.append_all_data(data)
            appended = data_manupulation.thirty_to_hourly(appended)
            result = data_manupulation.cut_into_monthly(appended, cut_off_index)
            result_elec = data_manupulation.hourly_ft_monthly_length(result)

            #Overall
            #avg, sd = data_manupulation.overall_avg_sd(appended)

            #Monthly
            avg, sd = data_manupulation.monthly_avg_sd(appended, cut_off_index)
            
            #print(avg, "\n", sd)

            #print("total data length", len(result_elec), "max:", max(result_elec))



            #plot graph

            #consumpton
            #axs[count].plot(result, label="Elec")


            #average overall
            #avg_line = [avg]*len(result)
            #axs[count].plot(avg_line)
            
            #average monthly
            avg_line = [[i]*24 for i in avg]
            avg_line = list(np.reshape(avg_line, newshape=-1))
            #axs[count].plot(avg_line )
        except:
            result_elec = [0]*len(cut_off_index)*24
            

        ###########################################################################################

        """
        Gas 
        """
        try:
            #read file
            with open(f"\\{file}", "r") as f:
                data = json.load(f)


            #data manupulation 
            appended = data_manupulation.append_all_data(data)
            appended = data_manupulation.thirty_to_hourly(appended)
            result = data_manupulation.cut_into_monthly(appended, cut_off_index)
            result_gas = data_manupulation.hourly_ft_monthly_length(result)

            #Overall
            #avg, sd = data_manupulation.overall_avg_sd(appended)

            #Monthly
            avg, sd = data_manupulation.monthly_avg_sd(appended, cut_off_index)
            
            #print(avg, "\n", sd)

            #print("total data length", len(result_gas), "max:", max(result_gas))



            #plot graph

            #consumpton
            #axs[count].plot(result, label="Gas")


            #average overall
            #avg_line = [avg]*len(result)
            #axs[count].plot(avg_line)
            
            #average monthly
            avg_line = [[i]*24 for i in avg]
            avg_line = list(np.reshape(avg_line, newshape=-1))
            #axs[count].plot(avg_line )
        except:
            result_gas = [0]*len(cut_off_index)*24

        ###########################################################################################

        x = range(0, len(result_elec))
        axs[count].stackplot(x, result_elec, result_gas, labels=["Electricity", "Gas"])


        xlength = 144


        #setting
        axs[count].set_xlim(0, xlength)



        #add custom grid line
        for xpos in range(0, xlength, 24):
            axs[count].axvline(x=xpos, color='gray', linestyle='-', alpha=0.9, lw=0.5)

        #X tick
        tick_positions = list(range(0, 144))
        tick_labels = [str(i).zfill(2) for i in range(0,24)]*6
        axs[count].set_xticks(ticks=tick_positions, labels=tick_labels, rotation=45, fontsize=8)

        #Y tick
        #axs[count].set_ylim(top=8)
        axs[count].yaxis.set_major_locator(ticker.MultipleLocator(0.5))
        axs[count].yaxis.set_minor_locator(ticker.AutoMinorLocator())


        #Title
        axs[count].set_title(str(file.split(".")[0]))


        #Month Text:
        h_label = max(np.sum([result_elec,result_gas], axis=0))*0.95
        axs[count].text(10, h_label , r'Jan')
        axs[count].text(34, h_label , r'Feb')
        axs[count].text(58, h_label , r'Mar')
        axs[count].text(82, h_label , r'Apr')
        axs[count].text(106, h_label , r'May')
        axs[count].text(130, h_label , r'Jun')
        

        #label
        axs[count].set_ylabel('Hourly \nAverage Gas Consumption \n(kWh) \nper month')
        axs[-1].set_xlabel("Hours")




        #legend
        axs[count].legend(loc='upper right', fontsize=8, frameon=False)









        print("drawn")

        count+=1

        
        
        

    else:
        continue


#create a loop to update Y tick?




plt.subplots_adjust(left=0.10, right=0.9, top=0.95, bottom=0.04, wspace=0.4, hspace=0.3)
#plt.tight_layout(w_pad=2, h_pad=2)
plt.savefig("", dpi=300)
#plt.show()








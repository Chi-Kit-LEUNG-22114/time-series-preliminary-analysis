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




class find_peak():
    @staticmethod
    def monthly_peak(data:list, avg):
        every_day_peaks = {}

        for month,  monthly_data in enumerate(data):
            daily_matrix = [monthly_data[i:i+24] for i in range(0, len(monthly_data), 24)]
            every_day_peaks[month] = []
            for daily in daily_matrix:
                for hour, hourly_data in enumerate(daily):
                    if(hourly_data > avg[month]):
                        every_day_peaks[month].append(hour)



        monthly_peaks = {}

        for month, hours in every_day_peaks.items():
            arr = np.array(hours)
            unique, counts = np.unique(arr, return_counts=True)
            result = list(zip(unique, counts))

            result.sort(key=lambda x: x[1], reverse=True)


            monthly_peaks[month] = result[0:4]  # Store top 4 peak hours for each month

        return monthly_peaks
    
    @staticmethod
    def overall_peak(data:list, avg):                    #get from 1d-array from thirty_to_hourly()
        every_day_peaks = []

        for month,  monthly_data in enumerate(data):
            daily_matrix = [monthly_data[i:i+24] for i in range(0, len(monthly_data), 24)]
            for daily in daily_matrix:
                for hour, hourly_data in enumerate(daily):
                    if(hourly_data > avg[month]):
                        every_day_peaks.append(hour)


        arr = np.array(every_day_peaks)
        unique, counts = np.unique(arr, return_counts=True)
        total_result = list(zip(unique, counts))

        total_result.sort(key=lambda x: x[1], reverse=True)
        output = total_result[0:4]  # Store top 4 peak hours for the overall data

        return output, every_day_peaks



cols = ["Case"]
appending_cols = np.array([[f"{i}th", "freq"] for i in range(1,25)])
appending_cols.flatten()
cols.extend(appending_cols.flatten())

df = pd.DataFrame(
    columns=cols)



folder = ""



#Community 
for community in ["A", "B"]:
    
    overall_data = []


    for file in os.listdir(folder):

        if(community in file):
            print(community)
            with open(f"{folder}\\{file}", "r") as f:
                data = json.load(f)



            #data manupulation 
            appended = data_manupulation.append_all_data(data)
            appended = data_manupulation.thirty_to_hourly(appended)
            result = data_manupulation.cut_into_monthly(appended, cut_off_index)
            avg, sd = data_manupulation.monthly_avg_sd(appended, cut_off_index)



            _, cases_peak = find_peak.overall_peak(result, avg)

                        

            overall_data.extend(cases_peak)

            
    result = np.array(overall_data)
    unique, counts = np.unique(result, return_counts=True)
    total_result = list(zip(unique, counts))

    total_result.sort(key=lambda x: x[1], reverse=True)
    total_result = np.array(total_result)  # Store top 4 peak hours for the overall data
    total_result = total_result.flatten()

    df.loc[len(df)] = [community] + list(total_result)

        
print(df)
    

df.to_excel("", index=False)




import pandas as pd
import matplotlib.pyplot as plt

# Load data
file_path = 'NG_ROA_Case Study_Survey Data.xlsx'
sheet_name = 'SiTech Exit Survey Data - 2019'
df = pd.read_excel(file_path, sheet_name=sheet_name, header=1)
#filter on engineering
filtered_df = df[df['Function '] == 'Engineering and Sciences']
filtered_df

selected_columns = filtered_df[['Satisfied With Manager','Satisfied With Coworkers','Satisfied With Projects','Satisfied With Workload','Fit Well In Culture','Was Fun Place To Work','Had Climate Of Trust','Satisfied With Amount Of Control','Accomplishments Were Recognized','Involved In Decisions','Sense Of Personal Accomplishment','Compensated Fairly','Had Good Job Opportunities Within SiTech','Could Meet Career Goal','Had Opportunity To Do My Best','Manager Building Teamwork','Performance Fairly Evaluated','Manager Took Action','Senior Management Took Action','Senior Management Communicates Clearly']]

columns_to_plot = ['Satisfied With Manager','Satisfied With Coworkers','Satisfied With Projects','Satisfied With Workload','Fit Well In Culture','Was Fun Place To Work','Had Climate Of Trust','Satisfied With Amount Of Control','Accomplishments Were Recognized','Involved In Decisions','Sense Of Personal Accomplishment','Compensated Fairly','Had Good Job Opportunities Within SiTech','Could Meet Career Goal','Had Opportunity To Do My Best','Manager Building Teamwork','Performance Fairly Evaluated','Manager Took Action','Senior Management Took Action','Senior Management Communicates Clearly']

# Attrition & Regrettable
plt.figure(figsize=(7,7))
job_count = pd.DataFrame({'percentages':filtered_df['Dept'].value_counts() / len(filtered_df['Dept']) * 100 , 'counts': filtered_df['Dept'].value_counts()})
job_count['counts'][0:10].plot(kind='barh')
plt.xlabel('# of Engineers')
plt.title('(figure "4")')
plt.show()
job_count = job_count.sort_values('counts', ascending=True)
print(job_count)

    # Pie Chart for Exit Type
reg_count = pd.DataFrame({'percentages':filtered_df['Exit Type '].value_counts() / len(filtered_df['Exit Type ']) * 100 , 'counts': filtered_df['Exit Type '].value_counts()})
pd.DataFrame(filtered_df['Exit Type '])
filtered_df['Exit Type '].value_counts().plot.pie(autopct='%.1f%%', figsize=(6, 6))
plt.show()
reg_count = reg_count.sort_values('counts', ascending=True)
print(reg_count)

    #Stacked bar Chart
    # Reshape the data using pivot_table or groupby().unstack()
    # Pivot table with 'count' aggregation
pivot_counts = pd.pivot_table(
    filtered_df,
    values='Survey ID',      # Column to count (any non-null column works)
    index='Dept',    # Group by index
    columns='Exit Type ',  # Group by columns
    aggfunc='count',     # Function to size values
    fill_value=0         # Replace NaN counts with 0
)
pivot_counts['Total'] = pivot_counts.sum(axis=1)
print("\nPivoted DataFrame:")

pivot_counts_sorted = pivot_counts.sort_values('Total', ascending=True)
print(pivot_counts_sorted)
# Optional: drop the 'Total' helper column before plotting if you don't need it in the chart itself
pivot_counts_sorted = pivot_counts_sorted.drop('Total', axis=1)


    #Plot the pivoted DataFrame as a stacked bar chart
ax = pivot_counts_sorted.plot(kind='barh', stacked=True, rot=0,  # rot=0 keeps x-axis labels horizontal
                   title='Count by Dept and Exit Type')
ax.set_ylabel('Total Count')
plt.show()



#Reason To leave
    # Define the grid dimensions (5x4 for this example)
fig, axes = plt.subplots(nrows=4, ncols=5, figsize=(10, 8))
    # axes is a 2D array

    # Iterate over axes (flattened to 1D) and plot
for i, ax in enumerate(axes.flatten()):
    if i < len(selected_columns.columns):
        ax.hist(selected_columns.iloc[:, i], bins=5, color='skyblue', edgecolor='black')
        ax.set_title(f'Histogram of {selected_columns.columns[i]}')
        ax.set_xticks([1,2,3,4,5])
    else:
        ax.set_axis_off() # Hide empty subplots

plt.tight_layout() # Optimize layout
plt.show() # Display plot
# Main Reason For Leaving
filtered_df['Main Reason For Leaving'].value_counts(ascending=True).plot(kind='barh', title='Main Reason For Leaving', xlabel='Category', ylabel='Frequency')
plt.show()
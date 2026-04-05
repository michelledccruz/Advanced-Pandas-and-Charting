print("miccru0585") 

  

import pandas as pd 

import matplotlib.pyplot as plt 

  

def main(): 

    # create a list of 10 student names 

    students = ["Ava", "Liam", "Noah", "Emma", "Olivia", "Elijah", "Sophia", "James", "Mia", "Lucas"] 

  

    # create a list of subjects that repeats for each student 

    subjects = ["Math", "Science"] * 10 

  

    # create a list of student names that repeats twice for the MultiIndex 

    student_names = [] 

    for name in students: 

        student_names.append(name) 

        student_names.append(name) 

  

    # create a MultiIndex using student names and subjects 

    index = pd.MultiIndex.from_arrays([student_names, subjects], names=["Student", "Subject"]) 

  

    # create a list of grades for each student in both subjects 

    grades = [88, 91, 76, 84, 93, 89, 85, 90, 79, 83, 95, 94, 87, 86, 82, 80, 91, 92, 78, 85] 

  

    # create the DataFrame with the grades 

    df = pd.DataFrame({"Grade": grades}, index=index) 

  

    # display the DataFrame 

    print(df) 

  

    # group the data by subject and find the average grade 

    average_grades = df.groupby(level="Subject").mean() 

  

    # display the grouped averages 

    print() 

    print(average_grades) 

  

    # create a vertical bar graph of the average grades by subject 

    average_grades.plot(kind="bar", legend=False) 

  

    # add a title to the graph 

    plt.title("Average Grade by Subject") 

  

    # label the x-axis 

    plt.xlabel("Subject") 

  

    # label the y-axis 

    plt.ylabel("Average Grade") 

  

    # show the graph 

    plt.show() 

  

main() 

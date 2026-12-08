import csv
import matplotlib.pyplot as plt
import pandas as pd
namelist = list()
courselist = list()
attendancelist = list()
dict1 = {"Name":namelist , "Course":courselist , "Attendance":attendancelist}


class Student:
    def __init__(self, name, course , attendance):
        self.name = name
        self.course = course
        self.attendance = attendance

    def data(self):
        namelist.append(self.name)
        courselist.append(self.course)
        attendancelist.append(self.attendance)

    def filewriter(self):
        with open("file.csv", "w") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(dict1.keys())
            writer.writerows(zip(*dict1.values()))

    def validate_roll_number(roll_number):
        if not isinstance(roll_number, int) or roll_number <= 0:
            raise InvalidRollNumberError(f"Invalid roll number: {roll_number}")
        return roll_number

    def attendance_percentage(self):
        n = int(input("Enter Number Of Classes Conducted: "))
        for i in attendancelist:
            att_percent = i/n * 100
            print(att_percent)
            if att_percent < 75:
                print(f"{namelist[attendancelist.index(i)]} is less than 75%")

    def graph(self):
        plt.bar(courselist,attendancelist)
        plt.show()

s1=Student("rahul","Math",1)
s2=Student("rahul","science",2)
s1.data()
s2.data()
s1.attendance_percentage()
s1.filewriter()
s1.graph()
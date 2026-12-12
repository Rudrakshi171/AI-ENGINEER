# CSV - Stands for "Comma Separated Values"

#  It is a file format used to store tabular data, such as a spreadsheet or database. Each line in a CSV file represents a row of data, and each value within that row is separated by a comma.


# Reading CSV Files

# import csv

# with open("student.csv",'r') as csv_file:
#     csv_reader=csv.reader(csv_file)

#     for line in csv_reader:
#         # print(line) 
#         print(line[0],line[2])  # Accessing specific columns by index (0 for first column, 2 for third column)



# Writing csv files 

# import csv

# with open("student.csv",'r') as csv_file:
#     csv_reader=csv.reader(csv_file)

#     with open("new_student.csv",'w') as new_file:
#         csv_writer=csv.writer(new_file,delimiter='\t')  # Using tab as a delimiter for the new CSV file


#         for line in csv_reader:
#             csv_writer.writerow(line)  # Writing each line from the original CSV to the new CSV file

            
# DictReader 
# import csv

# with open("student.csv" ,'r') as csv_file:
#     csv_reader=csv.DictReader(csv_file) 

#     for line in csv_reader:
#         print(line['Age'],line['Grade']) 
         # Accessing specific columns by their header names (student_id and grade) instead of index




# DictWriter
import csv


with open("student.csv",'r') as csv_file:
    csv_reader=csv.DictReader(csv_file)

    with open("new_student.csv",'w') as new_file:
        fieldnames=['ï»¿Student_id','Age','Gender','Grade']
        csv_writer=csv.DictWriter(new_file, fieldnames=fieldnames,delimiter='\t')

        # csv_writer.writeheader()  # Writing the header row

        for line in csv_reader:
            del line['Employed']
            csv_writer.writerow(line)  # Writing each line from the original CSV to the new CSV file using DictWriter


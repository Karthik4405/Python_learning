########## ELse with break###########
items=[1,5,7,9]
for i in items:
    if i%2==0:
        print("Even number is presented",i)
        break
else:
    print("No even numbers presented")


files=['loops.html','python.csv','css.csv','html.txt']
for file in files:
    if file.endswith('.csv'):
        print("csv file is found",file)
        break
else:
    print("No csv file is found")

# ############# Challenge ################
# file_list=['report.csv','data.xlsx','summary.docx','report.csv','data.csv']
# append_list=[]
# for i in file_list:
#     if i not in append_list:
#         append_list.append(i)
# print(append_list)
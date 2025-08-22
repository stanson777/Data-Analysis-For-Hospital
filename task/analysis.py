# write your code here
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

pd.set_option('display.max_columns', 8)


dataframes=[pd.read_csv(x) for x in ["general.csv","prenatal.csv","sports.csv"]]



#for i in range(len(dataframes)):
#   print(dataframes[i].columns)




dataframes[1].rename(columns={'HOSPITAL':'hospital','Sex':'gender'},inplace=True)
dataframes[2].rename(columns={'Hospital':'hospital','Male/female':'gender'},inplace=True)


concated=pd.concat([dataframes[0],dataframes[1],dataframes[2]],ignore_index=True)


concated.drop(columns=['Unnamed: 0'],inplace=True)


sampled_df=concated.sample(n=20, random_state=30)




#print(concated)
#print(concated.info())


corrected_df=concated['children']

for index,row in concated.iterrows():
    #print(index,row['children'])
    columns=["bmi", "diagnosis" , "blood_test", "ecg", "ultrasound", "mri", "xray", "children", "months"]
    for column in columns:
        if row[column]==np.nan:
            row[column]=0

columns=["bmi", "diagnosis" , "blood_test", "ecg", "ultrasound", "mri", "xray", "children", "months"]

for i in columns:
    concated.replace({i:np.nan},0,inplace=True)


concated.loc[(concated["gender"]=="man") | (concated["gender"]=="male") ,"gender"]="m"
concated.loc[(concated["gender"]=="woman") | (concated["gender"]=="female"),"gender"]="f"


for index, row in concated.iterrows():
    if row['hospital']=="prenatal":
        concated.iloc[index,1]="f"

concated=concated.dropna()

#print("Data shape:",concated.shape)

sampled_df=concated.sample(n=20, random_state=30)

#print(sampled_df)

#Which hospital has the highest number of patients?
#print(concated.info())

#print(concated['hospital'].unique())

grouped=concated['hospital'].value_counts()
#print("The answer to the 1st question is general")


#What share of the patients in the general hospital suffers from stomach-related issues? Round the result to the third decimal place.
stomach_related_pacients=concated[(concated["diagnosis"]=="stomach")&(concated['hospital']=="general")]
general_patients=concated[concated['hospital']=='general']


#print(round(len(stomach_related_pacients)/len(general_patients),3))
#print("The answer to the 2nd question is 0.325")

#What share of the patients in the sports hospital suffers from dislocation-related issues? Round the result to the third decimal place.
sport_hospitals=concated[concated["hospital"]=="sports"]
dislocation_related_injuries=concated[(concated["diagnosis"]=="dislocation")&(concated["hospital"]=="sports")]
#print(round(len(dislocation_related_injuries)/len(sport_hospitals),3))

#print("The answer to the 3rd question is 0.285")


#What is the difference in the median ages of the patients in the general and sports hospitals?

#print(int(general_patients['age'].mean()-sport_hospitals['age'].mean()))
#print("The answer to the 4th question is 19")

#In which hospital the blood test was taken the most often

only_positve=concated[concated["blood_test"]=="t"]

grouped0=only_positve.groupby("hospital")['blood_test'].count()

#print(grouped0)


#How many blood tests were taken?
grouped1=concated.groupby("blood_test")["hospital"].count()
#print(grouped1)

#print("The answer to the 5th question is prenatal,325 blood tests")



plt.hist(concated["age"],bins=6)
plt.show()
print("The answer to the 1st question: 15-35")



grouped3=concated.groupby("diagnosis")["hospital"].count()

grouped3.plot(kind='pie')
plt.show()


print("The answer to the 2nd question: pregnancy")
prenatal_hospitals=concated[concated['hospital']=='prenatal']['height']
sports_hospitals=concated[concated['hospital']=='sports']['height']
general_hospitals=concated[concated['hospital']=='general']['height']



plt.violinplot([prenatal_hospitals,sports_hospitals,general_hospitals],showmeans=True)
plt.show()

print("The answer to the 3rd question: It's because there is other measure unit in sports hospital");

import pandas as pd 
import matplotlib.pyplot as plt

df = pd.read_excel("student.xlsx")
df['total']=df[['hindi','english','math','science','sst']].sum(axis=1)
df['persentage']=(df['total'] / 500) * 100

def grade(p):
    if p>=90:
        return 'A'
    elif p>=75:
        return 'B'
    elif p>=60:
        return 'C'
    else:
        return 'Fail'

df['grade']=df['persentage'].apply(grade)
df['renk']=df['persentage'].rank(ascending=False)

topper=df.loc[df['persentage'].idxmax()]
print("topper:",topper['name'])
df.to_excel("reault_output.xlsx",index=False)

plt.bar(df['name'],df['persentage'],color='green')
# plt.bar(df['name'],df['persentage'])
plt.xlabel("students")
plt.ylabel("persentage")
plt.title("student performace")

for i in range(len(df)):
    print(df.loc[i])
plt.show()

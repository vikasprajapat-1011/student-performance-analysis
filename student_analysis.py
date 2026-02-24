import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os
print(os.getcwd())

df = pd.read_csv("student_marks.csv")
print(df)

# # find the average of students
df["Average"] = df["Total"] / 4
print("Top 10 Average\n",df["Average"].head(10))

# Topper & weak student
# idxmax:- give index number of maximum value of 'total'
# idxmin:- give index number of minimum value of 'total'
topper = df.loc[df["Total"].idxmax()]
weak = df.loc[df["Total"].idxmin()]

print("topper student\n",topper)
print("weak student\n",weak)

# visualization
# Top 15 students
top_n = df.sort_values(by="Average", ascending=False).head(15)
# topper average
max_avg = top_n["Average"].max()

# bar:-
plt.figure()
plt.title("Top 15 students")
plt.xlabel("Students")
plt.ylabel("Average")
color = ["red" if avg == max_avg else "blue" for avg in top_n["Average"]]
plt.bar(top_n["Name"], top_n["Average"], color=color)
plt.xticks(rotation=40)
# plt.show()

# boxplot:-
plt.figure()
sns.boxplot(data=df.iloc[:, 1:5],showmeans=True,notch=True)
plt.title("Subject-wise Marks Distribution")
# plt.show()

# heatmap:-
plt.figure()
avg_marks = df[["Maths", "Physics", "Chemistry", "English"]].mean()
sns.heatmap(avg_marks.to_frame().T,annot=True,cmap="coolwarm")
plt.title("Marks Heatmap")
# plt.show()

# countplot:-
plt.figure(figsize=(6,4))
a=sns.countplot(x="Grade", data=df)
plt.title("Grade Distribution of students")
plt.xlabel("Grade")
plt.ylabel("Number of Student")

for container in a.containers:
    a.bar_label(container, fmt='%d',label_type='edge')
plt.show()

{\rtf1\ansi\ansicpg1252\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fnil\fcharset0 Monaco;\f1\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 \
# enter  four test  scores\
test1   =   float(input("Enter your first test score: "))\
test2 = float(input("Enter your second test score: "))\
test3 = float(input("Enter your third test score: "))\
test4 = float(input("Enter your fourth test score: "))\
\
# calculate  the original  average\
average = (test1 + test2 + test3 + test4) / 4\
\
# determine the  original letter grade\
if average >= 90:\
    grade  = "A"\
elif average >= 80:\
    grade = "B"   \
elif average >= 70:\
    grade = "C"\
elif average >= 60:\
    grade = "D"\
else:\
    grade = "F"\
\
# drop the lowest  test score\
lowest = min(test1, test2, test3, test4)\
\
# calculate the  new average using the other three scores\
new_average = (test1 + test2 + test3 + test4 - lowest) / 3\
\
# determine the new letter grade\
if new_average >= 90:\
    new_grade = "A"\
elif new_average >   = 80:\
    new_grade = "B"\
elif new_average >= 70:\
    new_grade = "C"\
elif new_average >= 60:\
    new_grade = "D"\
else:\
    new_grade = "F"\
\
# display results\
print("\\nOriginal Test Average:", round(average, 2))\
print("Original Letter Grade:", grade)\
\
print("\\nLowest Test Score Dropped:", lowest)\
print("New Test Average:", round(new_average, 2))\
print("New Letter Grade:", new_grade)
\f1 \
}
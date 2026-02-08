
############### python enumerate() ###############
"""
fruits = ['apple', 'banana', 'cherry']
for index, value in enumerate(fruits):
    print(f"Index: {index}, Value: {value}")


seasons = ['spring', 'summer', 'fall', 'winter']
for index, season in enumerate(seasons, start=111):
    print(f"{index} {season}")

colors = ('red', 'green', 'blue')
for i, color in enumerate(colors):
    print(f"Color {i}: {color}")

word = "WelcomeToPython"
for i, char in enumerate(word):
    print(f"Character at index {i}: {char}")
"""
#############################################    

txt_data =  """Last lesson we learned that there are a lot of questions to consider when you first look at a data set
including whether you should clean or transform the data We touched briefly on a few basic operations
to prepare data for analysis but the Titanic data set was pretty clean to begin with Data you encounter
in the wild won't always be so friendly Text data in particular can be extremely messy and difficult to
work with because it can contain all sorts of characters and symbols that may have little meaning for your
analysis This lesson will cover some basic techniques and functions for working with text data in Python
To start we'll need some text data that is a little messier than the names in the Titanic data set
As it happens Kaggle has a data exploration competition giving users access to a database of comments made
on Reddit.com during the month of May 2015. Since the Minnesota Timberwolves are my favorite basketball team
let's extract the comments from the team's fan subreddit and use it as an example of messy text for this lesson
Let's start by loading the data and checking its structure and a few of the comments"""
txt_data = txt_data.split("\n")
each_word_in_statement = []
for x in txt_data:
    each_word_in_statement.append(x.split(" "))
#print(each_word_in_statement)

for ind, val in enumerate(each_word_in_statement):
   print(f'index {ind},  text_data {val}')

## question - which list contains word "data" and what is the index for word "data"
## soving using loop
print(len(each_word_in_statement))
req_lst = []
for chk in each_word_in_statement:
    if "data" in chk:
        req_lst.append(chk)
        print(f'index {chk.index("data")}, list {chk}')
print(len(req_lst))
print(req_lst)

# solving using list comprehension
req_lst = [[chk.index("data"),chk] for chk in each_word_in_statement if "data" in chk]
print(len(req_lst))
for i in req_lst:
    print(i)









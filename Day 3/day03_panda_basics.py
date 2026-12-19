import pandas as pd

# Let's generate a test file
csv_data = """Sample,Group,Protein_A,Protein_B
S1,Control,10,30
S2,Control,15,28
S3,Treatment,45,35
S4,Treatment,50,32
"""
with open("experiment.csv", "w") as f:
    f.write(csv_data)

df = pd.read_csv("experiment.csv")
print(df,
      end="\n\n")
# Can you spot the difference between this output and the output that NumPy gives?
# Pandas will automatically add index. And the input can have both numbers and words
# Another thing to be noticed is that header and index do not count in the dimension of the table.
print(df.shape,
      end="\n\n")
# So the shape is (4, 4)

print(df.head(2),
      end="\n\n")
# Can you guess the output? Sometimes it is not possible to show all the data in the table, so by using head(n), you can only show the data of the first n rows.
print(df.head(),
      end="\n\n")
# If you do not enter any number, pandas shows the first 5 rows by default (here it shows the whole table because we only have 4 rows).

print(df.tail(2),
      end="\n\n")
# This works the same way head() does, just count backwards.

df.info()
print()
# This gives you the information of the table. Remember NOT to add print()!
# There are some important lines you should pay attention to. 1: RangeIndex, which tells you how many entries are there. 2: non-null, which tells you that there are no empty entries. For example, if you have 100 entries but only 95 non-nulls, then you know there are 5 missing values. 3: Dtype, which tells you the type of your input.

print(df.describe(),
      end="\n\n")
# This is a very useful code that could generate the statistic summary of your number entries.
print(df.describe(include="all"),
      end="\n\n")
# However, if you add this in the bracket,the output will include all columns, including strings. So you could see NaN value (not a number).
print(df.describe(percentiles=[0.1, 0.5, 0.9]),
      end="\n\n")
# The default percentiles are 25%, 50% and 75%. By including this "percentiles=[]" you could generate custom percentiles.

protein_a = df["Protein_A"]
print(protein_a,
      end="\n\n")
# Sometimes you only want to read some specific items in the table so this code becomes very handy. By using single square brackets [], you tell pandas to return a 1-D Series.
subset = df[["Sample", "Protein_A"]]
print(subset,
      end="\n\n")
# And if you use double square brackets [[]] with a list of columns, you will get a 2-D DataFrame.

condition = df["Protein_A"] > 20
print(condition,
      end="\n\n")
# If we want to see particular entries, we need filtering. We will start simple. This "condition" is called "Boolean Mask".

high_protein = df[df["Protein_A"] > 20]
print(high_protein,
      end="\n\n")

treatment = df[df["Group"] == "Treatment"]
print(treatment,
      end="\n\n")
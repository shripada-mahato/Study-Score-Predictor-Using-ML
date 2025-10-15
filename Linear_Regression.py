# predict student marks by their study hour 
# by using LinearRegression model
# import LinearRegression Model from sub module linear_model in main Sciki-Learn Library
from sklearn.linear_model import  LinearRegression

# create a variable and import the LinearRegression
model = LinearRegression()

# use the dataset for predicting actual marks
X = [1],[2],[3],[4],[5]
Y = [40,60,75,85,95]

# fit() method use for to learn from the dataset and implement on actuall value
model.fit(X,Y)
hour = float(input("Enter the Study Hour:- "))

# use the predict() method for predict value according to the provided da
predict_marks = model.predict([[hour]])
print(f"If You Study {hour} Hour Regularly then You Get {predict_marks} Marks!")

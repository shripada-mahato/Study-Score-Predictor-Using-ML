# import logisticregression model from the sub module of linear_model in scikit-learn
from sklearn.linear_model import LogisticRegression

#create a dataset
study_hour = [1],[2],[3],[4],[5]
result = [0,0,1,1,1]

# import the LogisticRegression() model and store it in a particuler variable
model = LogisticRegression()

# fit the model according to the dataset
model.fit(study_hour,result)

# enter study hour by user
hour = float(input("Enter The Study Hour:- "))

# predict the value according to the study hour on the dataset
# we know that LogisticRegression() give two binary-classified value(0 or 1)
student_status = model.predict([[hour]])

# if student_status value is 1 that you are passed
if student_status == 1:
  print(f" Congratulation if you study {hour} Hour regulary then  You Are Passed")

# student_status value is 0 that meant you are fail
else:
  print(f"Oops {hour} Hour Study not enogh to pass the Exam...!")

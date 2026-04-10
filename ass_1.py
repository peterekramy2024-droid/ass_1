from tkinter import *
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# AI Data

data = []
labels = []
model = KNeighborsClassifier(n_neighbors=3)

# Evaluate Function

def evaluate():
    try:
        gpa = float(gpa_entry.get())
        attendance_input = attendance_entry.get()
        attendance = int(attendance_input.replace('%', ''))

        # -------------------------
        # Rule-Based Decision
        # -------------------------
        if gpa >= 3.5 and attendance >= 85:
            result = "Excellent"
            label = 4
        elif gpa >= 3.0 and attendance >= 75:
            result = "Very Good"
            label = 3
        elif gpa >= 2.5 and attendance >= 65:
            result = "Good"
            label = 2
        elif gpa >= 2.0 and attendance >= 50:
            result = "Average"
            label = 1
        else:
            result = "At Risk"
            label = 0

        # Store Data

        data.append([gpa, attendance])
        labels.append(label)

        # Train AI Model

        if len(data) >= 6:
            # Split Data
            X_train, X_test, y_train, y_test = train_test_split(data, labels, test_size=0.2, random_state=42)
           
            # Train Model
            model.fit(X_train, y_train)

            # Prediction
            prediction = model.predict([[gpa, attendance]])[0]

            # Accuracy
            y_pred = model.predict(X_test)
            acc = accuracy_score(y_test, y_pred)

            mapping = {
                4: "Excellent (AI)",
                3: "Very Good (AI)",
                2: "Good (AI)",
                1: "Average (AI)",
                0: "At Risk (AI)"
            }

            result_label.config(
                text=f"{mapping[prediction]} | Accuracy: {round(acc*100,2)}%"
            )

        else:
            result_label.config(text=result + " (Rule-Based)")

    except:
        result_label.config(text="Invalid input!")

# GUI

app = Tk()
app.geometry('800x500')
app.title('Student Intelligent Agent')
app.config(bg='gray13')

Label(app, text="Student Intelligent Advisor", bg='gray13',
      fg='DarkSeaGreen1', font=('bold', 24)).place(x=200, y=50)

Label(app, text="GPA:", bg='gray13',
      fg='DarkSeaGreen1', font=('bold', 20)).place(x=100, y=150)

gpa_entry = Entry(app, font=('bold', 20), fg='firebrick1')
gpa_entry.place(x=300, y=150)

Label(app, text="Attendance:", bg='gray13',
      fg='DarkSeaGreen1', font=('bold', 20)).place(x=100, y=220)

attendance_entry = Entry(app, font=('bold', 20), fg='firebrick1')
attendance_entry.place(x=300, y=220)

Button(app, text="Evaluate", bg='khaki1',
       font=('bold', 25), command=evaluate).place(x=300, y=300)

result_label = Label(app, text="", bg='gray13',
                     fg='turquoise1', font=('bold', 18))
result_label.place(x=250, y=390)

Label(app, text="Name: Peter Ekramy", bg='gray13',font=('bold', 18) ,
      fg='red').place(x=200, y=450)

Label(app, text="ID: 2405718", bg='gray13',font=('bold', 18) ,
      fg='red').place(x=450, y=450)

app.mainloop()
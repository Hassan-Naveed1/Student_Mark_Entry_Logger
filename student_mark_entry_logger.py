import logging
import sys

#Creating a logger
logger = logging.getLogger(__name__)

#Setting the level for the logger 
logger.setLevel(logging.INFO)

#Creating a handler
student_handler = logging.StreamHandler(sys.stdout)

#Creating a formatter
formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)

#Assigning the formatter to the handler
student_handler.setFormatter(formatter)

#Assigning the handler to the logger
logger.addHandler(student_handler)

subjects = ["Math","English","History","Geography","Physics","Chemistry","Philosophy","Science","Gym"]
print("The Available Subjects are: ")
for subject in subjects:
    print(subject)


marks = {
    "Math": 0,
    "English": 0,
    "Science": 0,
    "Computer": 0,
    "History": 0
}

def display_marks():
    for subject_name,subject_marks in marks.items():
        print(subject_name,subject_marks)

while True:
    try:
        choice = input("Please enter a subject from the above: ")
        if choice not in subjects:
            raise ValueError(f"The entered subject {choice} doesnt exist")
        if choice.isdigit():
            raise ValueError(f"The entered subject {choice} should be String")

        for i in subjects:
            if i == choice:
                logger.info(f"The entered subject is: {choice}")
                if i in marks.keys():
                    mark_input = input(f"Please enter a your marks for the {choice}: ")
                    
                    if not mark_input.isdigit():
                        raise ValueError("Input is not a number")
                    mark = int(mark_input)
                    marks[choice] = mark
                    logger.info(f"Marks for {choice} has been updated to {marks[choice]}  ")
                    display_marks()

        
        continue_or_not = input("Would you like to continue? ")
        if continue_or_not.title() == "No":
            break

    except ValueError as e:
        logger.error(f"Invalid Input: {e}")
        continue
    


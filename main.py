##################### Extra Hard Starting Project ######################
import pandas
import random
import datetime as dt
import smtplib
import os

GMAIL_EMAIL = os.environ.get("MY_EMAIL")
GMAIL_PASSWORD = os.environ.get("MY_PASSWORD")

random_letter_name = ["letter_1", "letter_2", "letter_3"]

# 1. Update the birthdays.csv

# 2. Check if today matches a birthday in the birthdays.csv

dt = dt.datetime.now()


birthdays_csv = pandas.read_csv(filepath_or_buffer="birthdays.csv")
birthday_dict = birthdays_csv.loc[(birthdays_csv.month == dt.month) & (birthdays_csv.day == dt.day)]

# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv

if not birthday_dict.empty:
    letter = random.choice(random_letter_name)
    person_name = birthday_dict.name.item()
    person_email = birthday_dict.email.item()
    with open(f'letter_templates/{letter}.txt', 'r') as file:
        pointer = file.read()
        new_letter = pointer.replace("[NAME]",person_name)
        print(new_letter)



# 4. Send the letter generated in step 3 to that person's email address.

    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=GMAIL_EMAIL,password=GMAIL_PASSWORD)
        connection.sendmail(from_addr=GMAIL_EMAIL,to_addrs=person_email,msg=f'Subject:Happy Birthday\n\n{new_letter}')



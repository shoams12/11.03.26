# {'name': 'Dana Levi', 'email': 'dana@gmail.com', 'phone': '0501234567', 'job_title': 'Data Analyst'}
#
# --- Business Card ---
# Name: Dana Levi
# Email: dana@gmail.com
# Phone: 0501234567
# Job Title: Data Analyst


name = input("Enter name: ")
email = input("Enter email: ")
phone_number = input("Enter phone: ")
job_title = input("Enter job title: ")

business_card = {'name': name, 'email': email, 'phone': phone_number, 'job_title': job_title}
print(business_card)
print("--- Business Card ---")
print(f"Name: {business_card['name']} ")
print(f"Email: {business_card['email']} ")
print(f"Phone: {business_card['phone']} ")
print(f"Job Title: {business_card['job_title']} ")



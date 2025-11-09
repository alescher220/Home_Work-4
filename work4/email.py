from datetime import date
import math

# 1.
email = {
    "subject": "Project meeting",
    "from": "manager@example.com",
    "to": "alex@example.com",
    "body": "Hi Alex! Reminder: meeting at 15:00. See you!"
}

# 2.
send_date = date.today().strftime("%Y-%m-%d")
email["date"] = send_date

# 3.
email["from"] = email["from"].strip().lower()
email["to"] = email["to"].strip().lower()

# 4.
login, domain = email["from"].split('@')

# 5.
if email["body"].strip():
    email["short_body"] = email["body"].strip()[:10] + "..."
else:
    email["short_body"] = ""

# 6.
personal_domains = list(
    {'gmail.com', 'list.ru', 'yahoo.com', 'outlook.com', 'hotmail.com', 'icloud.com', 'yandex.ru', 'mail.ru', 'list.ru',
     'bk.ru', 'inbox.ru'})

corporate_domains = list(
    {'company.ru', 'corporation.com', 'university.edu', 'organization.org', 'company.ru', 'business.net'})

# 7.
assert not (set(personal_domains) & set(corporate_domains)), \
    "Списки доменов имеют пересечения!"

# 8.
is_corporate = domain in corporate_domains


# 9.
clean_body = email["body"].replace("\t", " ").replace("\n", " ")
email["clean_body"] = " ".join(clean_body.split())

# 10.
email["sent_text"] = (
    f"Кому: {email['to']}, "
    f"от {email['from']} "
    f"Тема: {email['subject']}, "
    f"дата {email['date']} "
    f"{email['clean_body']}"
)

# 11.
pages = math.ceil(len(email["sent_text"]) / 500)


# 12.
is_subject_empty = not email["subject"].strip()
is_body_empty = not email["body"].strip()


# 13.
masked_login = login[:2] + "***"
email["masked_from"] = f"{masked_login}@{domain}"

# 14.
personal_domains = [d for d in personal_domains if d not in ["list.ru", "bk.ru"]]


# Вывод результатов
print(email)
print(is_corporate, is_subject_empty, is_body_empty, pages)

import json
from ai_reply import generate_reply

MAIL_FILE = "mails.json"


def load_mails():
    try:
        with open(MAIL_FILE, "r") as file:
            return json.load(file)
    except:
        return []


def save_mails(mails):
    with open(MAIL_FILE, "w") as file:
        json.dump(mails, file, indent=4)


def send_mail(sender):
    receiver = input("Enter receiver name (User 1/User 2): ")
    subject = input("Enter subject: ")
    message = input("Enter message: ")

    mails = load_mails()

    mail = {
        "sender": sender,
        "receiver": receiver,
        "subject": subject,
        "message": message,
        "reply": ""
    }

    mails.append(mail)
    save_mails(mails)

    print("Mail sent successfully!")


def receive_mail(current_user):
    mails = load_mails()
    found = False

    for mail in mails:
        if mail["receiver"] == current_user:
            found = True

            print("\n===== NEW MAIL RECEIVED =====")
            print("From:", mail["sender"])
            print("Subject:", mail["subject"])
            print("Message:", mail["message"])

            if mail["reply"] == "":
                choice = input("Do you want AI reply? (yes/no): ")

                if choice.lower() == "yes":
                    reply = generate_reply(mail["message"])
                    mail["reply"] = reply

                    print("\n===== AI Generated Reply =====")
                    print(reply)

                    reply_mail = {
                        "sender": current_user,
                        "receiver": mail["sender"],
                        "subject": "Re: " + mail["subject"],
                        "message": reply,
                        "reply": "done"
                    }

                    mails.append(reply_mail)
                    save_mails(mails)

            else:
                print("Reply already sent.")

    if not found:
        print("No new mails found.")
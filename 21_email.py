import smtplib

hostname = 'smtp.gmail.com'
# email = sender_email
# password = sender_email_app_password

with smtplib.SMTP(host=hostname) as connection:
    connection.starttls()
    connection.login(user=email, password=password)
    connection.sendmail(
        from_addr=email,
        # to_addrs=receiver_email,
        msg=f'Subject:Profession Count!\n\n Hii this is test '
            f'message from python'
    )

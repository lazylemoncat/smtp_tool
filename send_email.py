import os
from dotenv import load_dotenv

from smtp_tool import SMTPConfig, send_email


def main():
    load_dotenv()
    cfg = SMTPConfig(
        host=os.getenv("SMTP_HOST"),
        port=int(os.getenv("SMTP_PORT", 25)),
        password=os.getenv("SMTP_PASSWORD"),
        sender_email=os.getenv("SMTP_SENDER_EMAIL"),
        use_tls=os.getenv("SMTP_USE_TLS", "true").lower() == "true",
        use_ssl=os.getenv("SMTP_USE_SSL", "false").lower() == "true",
    )

    msg_id = send_email(
        to_list=["2015922824@qq.com"],
        subject="测试邮件",
        body="这是一封测试邮件。",
        config=cfg,
        sender_name=os.getenv("SMTP_SENDER_NAME"),
    )
    print("发送成功, Message-ID:", msg_id)


if __name__ == "__main__":
    main()


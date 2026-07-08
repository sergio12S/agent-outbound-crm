import argparse
import imaplib
import os
import smtplib
import sys
import time
from email.mime.multipart import MIMEMultipart
import urllib.request
import json
from email.mime.text import MIMEText
from email.utils import formataddr
from pathlib import Path

# Load environment variables from .env file if present
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Root directory of the repository
ROOT_DIR = Path(__file__).resolve().parents[1]
TEMPLATES_DIR = ROOT_DIR / "templates"

def get_secret_from_vault(key):
    """Retrieve secret from local GBRAIN vault endpoint if available."""
    try:
        url = f"http://localhost:3030/vault/get?key={key}"
        req = urllib.request.Request(url, method="GET")
        with urllib.request.urlopen(req, timeout=2) as response:
            if response.status == 200:
                data = json.loads(response.read().decode())
                return data.get("value")
    except Exception:
        pass
    return None

def resolve_config():
    """Resolve configuration from environment variables or GBRAIN Vault."""
    config = {
        "SMTP_SERVER": os.environ.get("SMTP_SERVER"),
        "SMTP_PORT": os.environ.get("SMTP_PORT", "465"),
        "SENDER_NAME": os.environ.get("SENDER_NAME"),
        "SENDER_EMAIL": os.environ.get("SENDER_EMAIL"),
        "IMAP_SERVER": os.environ.get("IMAP_SERVER"),
        "IMAP_PORT": os.environ.get("IMAP_PORT", "993"),
    }

    # Vault fallbacks
    if not config["SMTP_SERVER"]:
        config["SMTP_SERVER"] = get_secret_from_vault("smtp_server") or "mail.privateemail.com"
    if not config["SENDER_NAME"]:
        config["SENDER_NAME"] = get_secret_from_vault("sender_name") or "[Founder Name]"
    if not config["SENDER_EMAIL"]:
        config["SENDER_EMAIL"] = get_secret_from_vault("sender_email") or "founder@yourdomain.com"
    if not config["IMAP_SERVER"]:
        config["IMAP_SERVER"] = get_secret_from_vault("imap_server") or "mail.privateemail.com"

    return config

def resolve_password(sender_email):
    """Resolve SMTP/IMAP password using environment, Vault, or interactive prompt."""
    # 1. Environment Variable
    password = os.environ.get("SMTP_PASSWORD")
    if password:
        return password

    # 2. Vault Fallbacks
    password = get_secret_from_vault("smtp_password")
    if password:
        return password
    
    password = get_secret_from_vault("vbrl_space_password")
    if password:
        return password

    # 3. Interactive Prompt
    try:
        import getpass
        password = getpass.getpass(f"Enter mail password for {sender_email}: ")
        return password
    except Exception:
        pass

    return None

def load_and_compile_template(template_name, name, intro_text):
    """Load template file and inject variables."""
    template_path = TEMPLATES_DIR / f"{template_name}.txt"
    if not template_path.exists():
        print(f"❌ Error: Template file not found at '{template_path}'")
        sys.exit(1)

    with open(template_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    if not lines or not lines[0].startswith("Subject:"):
        print(f"❌ Error: Template '{template_name}' must start with a 'Subject:' header line.")
        sys.exit(1)

    subject_line = lines[0].strip()
    subject = subject_line[len("Subject:"):].strip()
    
    # Body is everything after the first line (skipping an empty line if present)
    body_lines = lines[1:]
    if body_lines and body_lines[0].strip() == "":
        body_lines = body_lines[1:]
        
    body_template = "".join(body_lines)
    
    # Format variables
    try:
        compiled_subject = subject.format(name=name)
    except KeyError:
        compiled_subject = subject

    try:
        compiled_body = body_template.format(name=name, intro=intro_text or "")
    except KeyError as e:
        print(f"⚠️ Warning: Missing template variable key: {e}")
        compiled_body = body_template

    return compiled_subject, compiled_body

def append_to_imap_sent(config, msg_bytes, password):
    """Save a copy of the sent email into the IMAP Sent folder."""
    server = config.get("IMAP_SERVER")
    port = int(config.get("IMAP_PORT", "993"))
    sender = config.get("SENDER_EMAIL")

    if not server:
        print("ℹ️ IMAP logging skipped (IMAP_SERVER not configured).")
        return

    try:
        print(f"Connecting to IMAP Sent folder at {server}:{port}...")
        imap = imaplib.IMAP4_SSL(server, port, timeout=10)
        imap.login(sender, password)
        
        status, folder_list = imap.list()
        target_folder = "Sent"  # Default fallback
        
        if status == "OK":
            for folder in folder_list:
                folder_str = folder.decode('utf-8', errors='ignore')
                # Auto-detect standard sent folder names case-insensitively
                if any(sent_name in folder_str.lower() for sent_name in ['"sent"', 'sent', 'отправленные']):
                    parts = folder_str.split(' "/" ')
                    if len(parts) > 1:
                        target_folder = parts[1].strip('"')
                        break
        
        imap.select(target_folder)
        imap.append(target_folder, '\\Seen', imaplib.Time2Internaldate(time.time()), msg_bytes)
        imap.logout()
        print("✅ Copied message to Sent folder.")
    except Exception as e:
        print(f"⚠️ Warning: Could not save copy to Sent folder: {e}")

def send_email(to_email, name, template_name, custom_subject=None, intro_text=None, dry_run=True):
    config = resolve_config()
    
    # Load and format the template
    subject, body = load_and_compile_template(template_name, name, intro_text)
    
    # Override subject if specified via CLI
    if custom_subject:
        subject = custom_subject

    sender_name = config["SENDER_NAME"]
    sender_email = config["SENDER_EMAIL"]

    print("=" * 60)
    print(f"Recipient : {name} <{to_email}>")
    print(f"Sender    : {sender_name} <{sender_email}>")
    print(f"Subject   : {subject}")
    print("=" * 60)
    print(body)
    print("=" * 60)

    if dry_run:
        print("✨ DRY-RUN MODE: Email was not sent. Use --send to actually send it.")
        return True

    # Validate essential configurations
    if not config["SMTP_SERVER"]:
        print("❌ Error: SMTP_SERVER is not configured.")
        sys.exit(1)
    if not sender_email:
        print("❌ Error: SENDER_EMAIL is not configured.")
        sys.exit(1)

    password = resolve_password(sender_email)
    if not password:
        print("❌ Error: Mail password could not be resolved.")
        sys.exit(1)

    # Build MIME message
    msg = MIMEMultipart()
    msg["From"] = formataddr((sender_name, sender_email))
    msg["To"] = formataddr((name, to_email))
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    smtp_server = config["SMTP_SERVER"]
    smtp_port = int(config["SMTP_PORT"])

    try:
        print(f"Connecting to {smtp_server}:{smtp_port}...")
        
        # Determine protocol based on port
        if smtp_port == 465:
            server_class = smtplib.SMTP_SSL
        else:
            server_class = smtplib.SMTP

        with server_class(smtp_server, smtp_port, timeout=15) as server:
            if smtp_port != 465:
                server.ehlo()
                server.starttls()
                server.ehlo()
            server.login(sender_email, password)
            print("Logged in successfully. Sending email...")
            server.sendmail(sender_email, to_email, msg.as_string())
        
        print(f"✅ Success: Email sent to {to_email}!")
        
        # Save a copy to IMAP Sent folder
        append_to_imap_sent(config, msg.as_bytes(), password)
        return True
    except Exception as e:
        print(f"❌ Error sending email to {to_email}: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Pitch Campaign Outbox Agent CLI")
    parser.add_argument("--to", required=True, help="Recipient email address")
    parser.add_argument("--name", required=True, help="Recipient name (first name preferred)")
    parser.add_argument("--template", required=True, help="Template file name (without .txt extension)")
    parser.add_argument("--subject", help="Override template subject line")
    parser.add_argument("--intro", help="Personalized introductory statement/hook")
    parser.add_argument("--send", action="store_true", help="Send email (default is dry-run)")
    args = parser.parse_args()

    send_email(
        to_email=args.to,
        name=args.name,
        template_name=args.template,
        custom_subject=args.subject,
        intro_text=args.intro,
        dry_run=not args.send
    )

if __name__ == "__main__":
    main()

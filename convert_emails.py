#!/usr/bin/env python3
"""
Convert emails.txt to JavaScript array format
"""

def convert_emails_to_js():
    try:
        # Read the emails.txt file
        with open('emails.txt', 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # Process emails
        emails = []
        for line in lines:
            email = line.strip()
            if email and '@' in email and '.' in email:
                # Clean the email
                email = email.lower().strip()
                # Skip obvious non-email content
                if not any(skip in email for skip in ['---', '===', '___', '#', '//', '*']):
                    emails.append(f"            '{email}',")
        
        # Create JavaScript array
        js_content = f"""        // Embedded email list ({len(emails)} emails)
        const emailList = [
{chr(10).join(emails)}
        ];"""
        
        # Write to a new file
        with open('emails_js.txt', 'w', encoding='utf-8') as f:
            f.write(js_content)
        
        print(f"✅ Converted {len(emails)} emails to JavaScript format")
        print(f"📁 Output saved to: emails_js.txt")
        
        return js_content
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

if __name__ == "__main__":
    convert_emails_to_js()



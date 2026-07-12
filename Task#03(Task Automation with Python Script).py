import re

print("=" * 45)
print("      EMAIL ADDRESS EXTRACTOR")
print("=" * 45)

# File names
input_file = "data.txt"
output_file = "emails.txt"

try:
    # Open and read the text file
    with open(input_file, "r") as file:
        text = file.read()

    # Find all email addresses
    email_list = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    # Remove duplicate emails while keeping the original order
    unique_emails = []

    for email in email_list:
        if email not in unique_emails:
            unique_emails.append(email)

    # Save the extracted emails into a new file
    with open(output_file, "w") as file:
        for email in unique_emails:
            file.write(email + "\n")

    print("\nEmail extraction completed successfully!")
    print(f"Total Emails Found: {len(unique_emails)}")
    print(f"Saved in: {output_file}")

    print("\nExtracted Email Addresses:")
    print("-" * 40)

    for email in unique_emails:
        print(email)

except FileNotFoundError:
    print(f"\nError: '{input_file}' was not found.")
    print("Please create the file and try again.")

except Exception as error:
    print("\nSomething went wrong!")
    print("Error:", error)

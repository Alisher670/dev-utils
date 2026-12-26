def validate_email(email: str) -> bool:
    if not email:
        return False
    username, separator, domain = email.partition("@")
    return (
        separator == "@" and
        domain == "gmail.com" and
        len(username) >= 3 and
        " " not in email and
        username[0] != "." and
        username[-1] != "." and
        ".." not in username and
        all(char.isalnum() or char == "." for char in username)
    )
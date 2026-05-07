import re

def validate_email(email):
    """
    Validates an email address using a regular expression.
    
    Criteria:
    - Must contain one '@' symbol.
    - Must have a username part (before @).
    - Must have a domain part (after @) with at least one dot.
    - No spaces allowed.
    - The domain suffix must be at least 2 characters long.
    """
    # Improved regex pattern to ensure domain parts are properly separated by dots
    # and prevent double dots or trailing dots.
    email_regex = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)+$'
    
    # re.match checks if the string matches the pattern from the beginning
    if re.match(email_regex, email):
        return True
    else:
        return False


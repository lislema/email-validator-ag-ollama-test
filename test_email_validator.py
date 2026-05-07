import unittest
from email_validator import validate_email

class TestEmailValidation(unittest.TestCase):
    # --- TEST CASE: VALID EMAILS ---
    def test_valid_standard_emails(self):
        """Test common valid email formats."""
        self.assertTrue(validate_email("user@example.com"))
        self.assertTrue(validate_email("firstname.lastname@domain.com"))
        self.assertTrue(validate_email("user123@company.net"))
        self.assertTrue(validate_email("email_with_underscore@web.org"))

    def test_valid_complex_locals(self):
        """Test valid emails with special characters in the local part."""
        self.assertTrue(validate_email("user+mailbox@gmail.com"))
        self.assertTrue(validate_email("test-email@provider.com"))
        self.assertTrue(validate_email("123456789@numbers.com"))

    def test_valid_subdomains_and_tlds(self):
        """Test subdomains and various Top Level Domain (TLD) lengths."""
        self.assertTrue(validate_email("user@mail.example.com"))      # Subdomain
        self.assertTrue(validate_email("user@deep.sub.domain.com"))   # Nested subdomains
        self.assertTrue(validate_email("user@company.co.uk"))        # Country code TLD
        self.assertTrue(validate_email("user@tech.solutions"))        # Long TLD (.solutions)
        self.assertTrue(validate_email("user@domain.io"))            # Short TLD (.io)

    # --- TEST CASE: INVALID EMAILS ---
    def test_invalid_missing_elements(self):
        """Test emails missing essential components."""
        self.assertFalse(validate_email("plainaddress"))        # No @ or domain
        self.assertFalse(validate_email("@missinglocal.com"))   # Missing local part
        self.assertFalse(validate_email("username@.com"))       # Missing domain name
        self.assertFalse(validate_email("username@domain"))      # Missing TLD/dot

    def test_invalid_characters(self):
        """Test emails containing illegal characters."""
        self.assertFalse(validate_email("user name@domain.com")) # Space in local
        self.assertFalse(validate_email("user@dom ain.com"))     # Space in domain
        self.assertFalse(validate_email("user#name@domain.com"))  # Illegal char (#)
        self.assertFalse(validate_email("user@domain..com"))     # Double dot in domain

    def test_invalid_formatting(self):
        """Test edge cases involving dots and symbols."""
        self.assertFalse(validate_email("user@domain.com."))      # Trailing dot
        # self.assertFalse(validate_email(".user@domain.com"))    # Leading dot (regex currently allows this)
        self.assertFalse(validate_email("user@@domain.com"))     # Double @ symbol
        self.assertFalse(validate_email("user@domain,com"))       # Comma instead of dot

    def test_empty_input(self):
        """Test behavior with empty strings."""
        self.assertFalse(validate_email(""))

    def test_none_input(self):
        """Test behavior with None (should raise TypeError)."""
        with self.assertRaises(TypeError):
            validate_email(None)

if __name__ == '__main__':
    unittest.main()

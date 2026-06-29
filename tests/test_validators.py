"""Comprehensive tests for the validators module."""

from src.mathlib.validators import (
    is_strong_password,
    is_valid_credit_card,
    is_valid_date,
    is_valid_email,
    is_valid_ipv4,
    is_valid_phone,
    is_valid_url,
    sanitize_input,
)


class TestIsValidEmail:
    def test_valid(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_with_dots(self):
        assert is_valid_email("first.last@example.co.uk") is True

    def test_valid_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_missing_at(self):
        assert is_valid_email("userexample.com") is False

    def test_missing_domain(self):
        assert is_valid_email("user@") is False

    def test_empty(self):
        assert is_valid_email("") is False


class TestIsValidUrl:
    def test_http(self):
        assert is_valid_url("http://example.com") is True

    def test_https(self):
        assert is_valid_url("https://example.com/path") is True

    def test_no_protocol(self):
        assert is_valid_url("example.com") is False

    def test_ftp(self):
        assert is_valid_url("ftp://example.com") is False

    def test_empty(self):
        assert is_valid_url("") is False


class TestIsValidIpv4:
    def test_valid(self):
        assert is_valid_ipv4("192.168.1.1") is True

    def test_all_zeros(self):
        assert is_valid_ipv4("0.0.0.0") is True

    def test_max_values(self):
        assert is_valid_ipv4("255.255.255.255") is True

    def test_out_of_range(self):
        assert is_valid_ipv4("256.1.1.1") is False

    def test_too_few_octets(self):
        assert is_valid_ipv4("192.168.1") is False

    def test_leading_zeros(self):
        assert is_valid_ipv4("192.168.01.1") is False

    def test_non_numeric(self):
        assert is_valid_ipv4("abc.def.ghi.jkl") is False


class TestIsStrongPassword:
    def test_strong(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("Aa1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("lowercase1!") is False

    def test_no_lowercase(self):
        assert is_strong_password("UPPERCASE1!") is False

    def test_no_digit(self):
        assert is_strong_password("NoDigits!!") is False

    def test_no_special(self):
        assert is_strong_password("NoSpecial1") is False


class TestIsValidPhone:
    def test_with_country_code(self):
        assert is_valid_phone("+1-555-555-5555") is True

    def test_with_parens(self):
        assert is_valid_phone("(555) 555-5555") is True

    def test_dashes(self):
        assert is_valid_phone("555-555-5555") is True

    def test_digits_only(self):
        assert is_valid_phone("5555555555") is True

    def test_too_short(self):
        assert is_valid_phone("555-555") is False

    def test_letters(self):
        assert is_valid_phone("555-abc-5555") is False


class TestIsValidDate:
    def test_valid(self):
        assert is_valid_date("2024-01-15") is True

    def test_leap_year_feb29(self):
        assert is_valid_date("2024-02-29") is True

    def test_non_leap_year_feb29(self):
        assert is_valid_date("2023-02-29") is False

    def test_invalid_month(self):
        assert is_valid_date("2024-13-01") is False

    def test_invalid_day(self):
        assert is_valid_date("2024-01-32") is False

    def test_zero_month(self):
        assert is_valid_date("2024-00-15") is False

    def test_zero_day(self):
        assert is_valid_date("2024-01-00") is False

    def test_bad_format(self):
        assert is_valid_date("01/15/2024") is False

    def test_unsupported_format(self):
        assert is_valid_date("15-01-2024", fmt="DD-MM-YYYY") is False

    def test_century_leap_year(self):
        assert is_valid_date("2000-02-29") is True

    def test_century_non_leap(self):
        assert is_valid_date("1900-02-29") is False


class TestIsValidCreditCard:
    def test_valid_visa(self):
        assert is_valid_credit_card("4111 1111 1111 1111") is True

    def test_valid_with_dashes(self):
        assert is_valid_credit_card("4111-1111-1111-1111") is True

    def test_invalid_luhn(self):
        assert is_valid_credit_card("4111111111111112") is False

    def test_too_short(self):
        assert is_valid_credit_card("411111") is False

    def test_non_numeric(self):
        assert is_valid_credit_card("abcdefghijklmnop") is False

    def test_too_long(self):
        assert is_valid_credit_card("41111111111111111111") is False

    def test_luhn_doubling_over_9(self):
        # 5500000000000004 is a valid Mastercard test number with doubled digits > 9
        assert is_valid_credit_card("5500000000000004") is True


class TestSanitizeInput:
    def test_strip_html(self):
        assert sanitize_input("<b>bold</b>") == "bold"

    def test_strip_multiple_tags(self):
        assert sanitize_input("<p>hello</p><br/>world") == "helloworld"

    def test_trim_whitespace(self):
        assert sanitize_input("  hello  ") == "hello"

    def test_no_tags(self):
        assert sanitize_input("plain text") == "plain text"

    def test_nested_tags(self):
        assert sanitize_input("<div><span>text</span></div>") == "text"

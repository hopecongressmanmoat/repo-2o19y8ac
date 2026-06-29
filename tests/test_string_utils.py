"""Comprehensive tests for the string_utils module."""

from src.mathlib.string_utils import (
    camel_to_snake,
    capitalize_words,
    char_frequency,
    count_consonants,
    count_vowels,
    is_palindrome,
    levenshtein_distance,
    reverse,
    slugify,
    snake_to_camel,
    truncate,
)


class TestReverse:
    def test_word(self):
        assert reverse("hello") == "olleh"

    def test_empty(self):
        assert reverse("") == ""

    def test_single_char(self):
        assert reverse("a") == "a"

    def test_palindrome(self):
        assert reverse("racecar") == "racecar"


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_mixed_case(self):
        assert is_palindrome("RaceCar") is True

    def test_with_spaces_and_punctuation(self):
        assert is_palindrome("A man, a plan, a canal: Panama") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_empty(self):
        assert is_palindrome("") is True


class TestCapitalizeWords:
    def test_lowercase(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_mixed_case(self):
        assert capitalize_words("hELLO wORLD") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("python") == "Python"

    def test_empty(self):
        assert capitalize_words("") == ""


class TestCountVowels:
    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_no_vowels(self):
        assert count_vowels("bcdfg") == 0

    def test_mixed(self):
        assert count_vowels("hello") == 2

    def test_uppercase(self):
        assert count_vowels("HELLO") == 2


class TestCountConsonants:
    def test_all_consonants(self):
        assert count_consonants("bcdfg") == 5

    def test_no_consonants(self):
        assert count_consonants("aeiou") == 0

    def test_mixed(self):
        assert count_consonants("hello") == 3

    def test_with_non_alpha(self):
        assert count_consonants("h3llo!") == 3


class TestCharFrequency:
    def test_basic(self):
        result = char_frequency("aab")
        assert result == {"a": 2, "b": 1}

    def test_empty(self):
        assert char_frequency("") == {}

    def test_single_char(self):
        assert char_frequency("x") == {"x": 1}


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_custom_suffix(self):
        assert truncate("hello world", 9, suffix="--") == "hello w--"


class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_chars(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_multiple_spaces(self):
        assert slugify("hello   world") == "hello-world"

    def test_leading_trailing(self):
        assert slugify("  hello  ") == "hello"


class TestCamelToSnake:
    def test_camel_case(self):
        assert camel_to_snake("camelCase") == "camel_case"

    def test_pascal_case(self):
        assert camel_to_snake("PascalCase") == "pascal_case"

    def test_consecutive_caps(self):
        assert camel_to_snake("HTMLParser") == "html_parser"

    def test_already_snake(self):
        assert camel_to_snake("snake_case") == "snake_case"


class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("snake_case") == "snakeCase"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"

    def test_multiple_parts(self):
        assert snake_to_camel("my_long_variable_name") == "myLongVariableName"


class TestLevenshteinDistance:
    def test_identical(self):
        assert levenshtein_distance("abc", "abc") == 0

    def test_one_insertion(self):
        assert levenshtein_distance("abc", "abcd") == 1

    def test_one_deletion(self):
        assert levenshtein_distance("abcd", "abc") == 1

    def test_one_substitution(self):
        assert levenshtein_distance("abc", "aXc") == 1

    def test_empty_strings(self):
        assert levenshtein_distance("", "") == 0

    def test_one_empty(self):
        assert levenshtein_distance("abc", "") == 3

    def test_completely_different(self):
        assert levenshtein_distance("abc", "xyz") == 3

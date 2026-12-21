# REGEX_REPLACE function

Replaces the text that matches a regular expression with new text. You can limit the number of replacements, and choose whether the match is case-sensitive.

## Syntax

```
=REGEX_REPLACE(text, regex, new_text, [case_sensitive], [instance_num])
```

## Arguments

| Argument | Required | Description |
| --- | --- | --- |
| `text` | Yes | The text to search. |
| `regex` | Yes | The pattern to replace, written as a Python regular expression. |
| `new_text` | Yes | The text to put in place of each match. Use `""` to delete the matches. |
| `case_sensitive` | No | `TRUE` or 1 to make the match case-sensitive. `FALSE` or 0 to ignore case. The default is `TRUE`. |
| `instance_num` | No | The number of replacements to make, counted from left to right. 0, or leaving it out, replaces every match. The default is 0. |

## Returns

Text: `text` with the matches replaced. If nothing matches, `text` is returned unchanged.

## Remarks

- The pattern uses Python's `re` module. You need to be familiar with Python regular expressions. See the [Python `re` documentation](https://docs.python.org/3/library/re.html).
- Unlike `SUBSTITUTE`, which replaces exact text, this function replaces any text that fits a pattern.
- `instance_num` is the number of replacements, not the position of the match. With `instance_num` set to 2, the first two matches are replaced. In `SUBSTITUTE`, an instance number replaces that one occurrence only.
- `instance_num` must be a whole number that is not negative.
- `case_sensitive` accepts only `TRUE`, `FALSE`, 1 or 0.
- Spaces and the `#` character in `regex` are matched as they are typed.
- In `new_text`, `\1`, `\2` and so on refer to the groups in `regex`. To put a backslash in the result, type `\\`.
- A dot `.` does not match a line break, and `^` and `$` match only the start and the end of the whole text. To change this, start the pattern with a Python inline flag, such as `(?m)` so that `^` and `$` work on every line.
- An empty `regex` matches between every character. `REGEX_REPLACE("abc", "", "-")` returns `-a-b-c-`.
- The result is always text, even when `text` is a number.
- The function works on one value at a time. If you select several cells for `text`, `regex` or `new_text`, it returns `#VALUE!`. To apply it to a range, use `MAP` with `LAMBDA`, which are available in Excel 2024 or later and in Microsoft 365.
- A complex pattern on long text can be slow.

### Differences from the built-in REGEXREPLACE

Microsoft 365 has its own `REGEXREPLACE` function. `REGEX_REPLACE` is a different function:

- It uses Python regular expressions. The built-in function uses a different flavour of regular expression, called PCRE2, so some patterns behave differently.
- The optional arguments are in a different order. Here, `case_sensitive` comes before `instance_num`.
- The case argument has the opposite values. Here, `TRUE` or 1 means case-sensitive. In the built-in function, 0 means case-sensitive and 1 means case-insensitive.

## Errors

| Condition | Result |
| --- | --- |
| `text`, `regex` or `new_text` is a range of several cells | `#VALUE!` |
| `case_sensitive` is not `TRUE`, `FALSE`, 1 or 0 | `#VALUE!` |
| `instance_num` is negative, a decimal or not a number | `#VALUE!` |
| `regex` is not a valid regular expression | `#VALUE!` |
| `new_text` refers to a group that `regex` does not have | `#VALUE!` |

## Examples

| Formula | Result | Explanation |
| --- | --- | --- |
| `=REGEX_REPLACE("Order 2041 shipped on 12 May", "\d+", "N")` | `Order N shipped on N May` | `\d+` matches each run of digits. |
| `=REGEX_REPLACE("too    many   spaces", "\s+", " ")` | `too many spaces` | Each run of spaces becomes one space. |
| `=REGEX_REPLACE("a b c", " ", "_")` | `a_b_c` | A space in the pattern is matched as a space. |
| `=REGEX_REPLACE("Item #12 and #7", "#\d+", "ID")` | `Item ID and ID` | A `#` in the pattern is matched as a `#`. |
| `=REGEX_REPLACE("(555) 123-4567", "\D", "")` | `5551234567` | `\D` matches anything that is not a digit, and the empty text deletes it. |
| `=REGEX_REPLACE("abc", "\d", "#")` | `abc` | Nothing matches, so the text is unchanged. |

### Hiding part of a value

| Formula | Result | Explanation |
| --- | --- | --- |
| `=REGEX_REPLACE("amina@example.com", "^[^@]+", "***")` | `***@example.com` | `^[^@]+` matches everything before the `@`. |

### Using groups in the new text

| Formula | Result | Explanation |
| --- | --- | --- |
| `=REGEX_REPLACE("2026-12-21", "(\d{4})-(\d{2})-(\d{2})", "\3/\2/\1")` | `21/12/2026` | `\3`, `\2` and `\1` are the day, month and year groups, in the new order. |

### Limiting the number of replacements

| Formula | Result | Explanation |
| --- | --- | --- |
| `=REGEX_REPLACE("a1b2c3", "\d", "#")` | `a#b#c#` | Every match is replaced. |
| `=REGEX_REPLACE("a1b2c3", "\d", "#", TRUE, 2)` | `a#b#c3` | Only the first two matches are replaced. |
| `=REGEX_REPLACE("a1b2c3", "\d", "#", TRUE, 1)` | `a#b2c3` | Only the first match is replaced. |

### Case sensitivity

| Formula | Result | Explanation |
| --- | --- | --- |
| `=REGEX_REPLACE("Cat cat CAT", "cat", "dog")` | `Cat dog CAT` | The match is case-sensitive by default. |
| `=REGEX_REPLACE("Cat cat CAT", "cat", "dog", FALSE)` | `dog dog dog` | Case is ignored. |
| `=REGEX_REPLACE("Cat cat CAT", "cat", "dog", 0)` | `dog dog dog` | 0 means the same as `FALSE`. |
| `=REGEX_REPLACE("Cat cat CAT", "cat", "dog", 1)` | `Cat dog CAT` | 1 means the same as `TRUE`. |

### Line breaks

Cell `A1` contains `line1` and `line2` on two lines.

| Formula | Result | Explanation |
| --- | --- | --- |
| `=REGEX_REPLACE(A1, "^line", "X")` | `X1` and `line2` | `^` matches only the start of the whole text. |
| `=REGEX_REPLACE(A1, "(?m)^line", "X")` | `X1` and `X2` | `(?m)` makes `^` match at the start of every line. |

### Applying it to a range

Cells `A2:A4` contain `Room 12`, `Floor 3` and `Gate 7`.

| Formula | Result | Explanation |
| --- | --- | --- |
| `=MAP(A2:A4, LAMBDA(x, REGEX_REPLACE(x, "\s*\d+", "")))` | `Room`, `Floor`, `Gate` in three cells | `MAP` calls `REGEX_REPLACE` once for each cell, and the results spill down. |

### Errors

| Formula | Result | Explanation |
| --- | --- | --- |
| `=REGEX_REPLACE("abc", "(", "x")` | `#VALUE!` | `(` is not a valid regular expression. |
| `=REGEX_REPLACE("a1b2c3", "\d", "#", TRUE, -1)` | `#VALUE!` | `instance_num` cannot be negative. |
| `=REGEX_REPLACE("a1b2c3", "\d", "#", TRUE, 2.5)` | `#VALUE!` | `instance_num` cannot be a decimal. |
| `=REGEX_REPLACE("Cat cat", "cat", "dog", 2)` | `#VALUE!` | `case_sensitive` must be `TRUE`, `FALSE`, 1 or 0. |
| `=REGEX_REPLACE("abc", "(a)", "\5")` | `#VALUE!` | The pattern has no fifth group. |
| `=REGEX_REPLACE(A2:A4, "\d", "")` | `#VALUE!` | `text` is a range of several cells. |

## Design notes

- **Why it exists.** Excel's built-in regular expression functions are available only in Microsoft 365. This function brings regular expressions to desktop Excel versions that do not have them, using Python's `re` module through xlOil.
- **Why a number of replacements.** `instance_num` works like the `count` argument of Python's `re.sub`: it sets how many matches are replaced, counting from the left.

## See also

[SUBSTITUTE](https://support.microsoft.com/en-US/excel/functions/substitute-function), [MAP](https://support.microsoft.com/en-US/excel/functions/map-function), [LAMBDA](https://support.microsoft.com/en-US/excel/functions/lambda-function), [Python `re`](https://docs.python.org/3/library/re.html)

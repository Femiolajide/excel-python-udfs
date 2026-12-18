# GET_HELP_URL function

Returns the link to the online documentation page of one of the functions in this repository.

## Syntax

```
=GET_HELP_URL(function_name)
```

## Arguments

| Argument | Required | Description |
| --- | --- | --- |
| `function_name` | Yes | The name of the function, as text. The name is not case-sensitive, and spaces before and after it are ignored. |

## Returns

Text: the web address of the function's documentation page.

## Remarks

- The function finds the links of the functions in this repository only. These are `TEXT_BETWEEN`, `UNPIVOT_TABLE`, `REORDER_COLUMN` and `GET_HELP_URL`.
- Enter the name in quotation marks, or refer to a cell that contains it.
- The result is plain text. To make it a clickable link, wrap it in the `HYPERLINK` function.
- The function takes one name at a time. If you select several cells, it returns `#VALUE!`. To look up many names, use `MAP` with `LAMBDA`, which are available in Excel 2024 or later and in Microsoft 365.
- A name that is a number, TRUE or FALSE, or empty is treated as text and is not found.
- Opening a link needs an internet connection.

## Errors

| Condition | Result |
| --- | --- |
| `function_name` is a range of several cells | `#VALUE!` |
| `function_name` is not one of the supported functions | `#N/A` |
| `function_name` is empty | `#N/A` |

## Examples

| Formula | Result | Explanation |
| --- | --- | --- |
| `=GET_HELP_URL("TEXT_BETWEEN")` | `https://github.com/etiyeri/excel-python-udfs/blob/main/docs/TEXT_BETWEEN.md` | The link to the `TEXT_BETWEEN` page. |
| `=GET_HELP_URL("text_between")` | The same link | The name is not case-sensitive. |
| `=GET_HELP_URL("  Unpivot_Table  ")` | `https://github.com/etiyeri/excel-python-udfs/blob/main/docs/UNPIVOT_TABLE.md` | Spaces before and after the name are ignored. |
| `=GET_HELP_URL(A2)` | The link for the name in `A2` | `A2` contains `REORDER_COLUMN`. |

### Making the link clickable

| Formula | Result | Explanation |
| --- | --- | --- |
| `=HYPERLINK(GET_HELP_URL("TEXT_BETWEEN"), "Documentation")` | A clickable `Documentation` link | Selecting it opens the `TEXT_BETWEEN` page in your browser. |
| `=HYPERLINK(GET_HELP_URL(A2), A2)` | A clickable link showing the name in `A2` | The link text is the function name. |

### Looking up several names

Cells `A2:A4` contain `TEXT_BETWEEN`, `UNPIVOT_TABLE` and `REORDER_COLUMN`.

| Formula | Result | Explanation |
| --- | --- | --- |
| `=MAP(A2:A4, LAMBDA(x, GET_HELP_URL(x)))` | Three links, spilled down | `MAP` calls the function once for each name. |

### Errors

| Formula | Result | Explanation |
| --- | --- | --- |
| `=GET_HELP_URL("SUM")` | `#N/A` | `SUM` is not a function in this repository. |
| `=GET_HELP_URL("")` | `#N/A` | The name is empty. |
| `=GET_HELP_URL(A2:A4)` | `#VALUE!` | The argument is a range, not a single name. |

## Design notes

- **Why it exists.** xlOil does not yet let a function link to online documentation, as built-in Excel functions do. This function brings the documentation link into the cell instead.
- **Why a dictionary.** Each function name is matched to the address of its page, so a lookup is immediate. A name that is not in the dictionary returns `#N/A`, like a failed lookup in Excel.
- **Adding a function.** When you add a function to the repository, add its name to the list of documented pages in the code, once its page is in the `docs` folder.

## See also

[HYPERLINK](https://support.microsoft.com/en-us/excel/functions/hyperlink-function), [MAP](https://support.microsoft.com/en-us/excel/functions/map-function), [LAMBDA](https://support.microsoft.com/en-us/excel/functions/lambda-function)

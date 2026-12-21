# REORDER_COLUMN function

Moves the columns you choose to the front of a range, in the order you list them. The other columns follow in their original order.

## Syntax

```
=REORDER_COLUMN(array, column_index1, [column_index2], ...)
```

## Arguments

| Argument | Required | Description |
| --- | --- | --- |
| `array` | Yes | The range to rearrange. The first row must contain the column headers. |
| `column_index1` | Yes | The position of the first column to bring to the front, counted from 1 across `array`. A negative number counts from the end: -1 is the last column. |
| `column_index2`, ... | No | The positions of more columns to place after the first, in the order you list them. You can add as many as you need. |

## Returns

A table that spills into the cells below and to the right of the formula. It has the same headers and data as `array`, with the columns rearranged. No column is dropped or repeated, and the rows stay as they are.

## Remarks

- The first row of `array` must be the header row, and it must contain at least one value.
- Empty rows and columns at the edges of the selection are ignored. Select only your headers and data.
- Enter each position as a separate argument. A range or an array constant such as `{1,3}` is not accepted.
- A position must be a whole number. 0 is not valid.
- Columns you do not list follow the listed columns in their original order.
- A column named more than once is placed once, at its first position. This includes a column named by both a positive and a negative position, such as 1 and -4 in a range with four columns.
- If only the header row is selected, the result is the header row in the new order, with no data.
- Columns are chosen by position, not by header. If several columns share a header, only the column in the position you give moves.
- Dates in the range come out as Excel serial numbers. Format the result as dates if you need them.
- The function moves columns only. It does not sort the rows.

## Errors

| Condition | Result |
| --- | --- |
| `array` is not a range, for example a single cell or text, or it is empty | `#VALUE!` |
| The first row of `array` has no values | `#VALUE!` |
| No column position is given | `#VALUE!` |
| A position is not a whole number, for example 2.5, text, TRUE or FALSE, an empty argument or a range | `#VALUE!` |
| A position is 0 | `#VALUE!` |
| A position is larger than the number of columns in `array`, counting from either end | `#VALUE!` |
| The cells where the table would spill are not empty | `#SPILL!` |

## Examples

Cells `A1:D3` contain:

| Name | Jan | Feb | Mar |
| --- | ---: | ---: | ---: |
| Ann | 10 | 20 | 30 |
| Ben | 11 | 21 | 31 |

### Bringing one column to the front

`=REORDER_COLUMN(A1:D3, 4)` moves the fourth column, `Mar`, to the front.

| Mar | Name | Jan | Feb |
| ---: | --- | ---: | ---: |
| 30 | Ann | 10 | 20 |
| 31 | Ben | 11 | 21 |

### Bringing several columns to the front

| Formula | Column order of the result | Explanation |
| --- | --- | --- |
| `=REORDER_COLUMN(A1:D3, 3)` | Feb, Name, Jan, Mar | `Feb` is column 3. |
| `=REORDER_COLUMN(A1:D3, 4, 2)` | Mar, Jan, Name, Feb | `Mar` first, then `Jan`. The others follow in their original order. |

### Counting from the end

| Formula | Column order of the result | Explanation |
| --- | --- | --- |
| `=REORDER_COLUMN(A1:D3, -1)` | Mar, Name, Jan, Feb | -1 is the last column. |
| `=REORDER_COLUMN(A1:D3, -1, -2)` | Mar, Feb, Name, Jan | The last column, then the second to last. |

### Reversing the columns

`=REORDER_COLUMN(A1:D3, 4, 3, 2, 1)` lists every column, so the result is the reverse of the original.

| Mar | Feb | Jan | Name |
| ---: | ---: | ---: | --- |
| 30 | 20 | 10 | Ann |
| 31 | 21 | 11 | Ben |

### A column named twice

| Formula | Column order of the result | Explanation |
| --- | --- | --- |
| `=REORDER_COLUMN(A1:D3, 2, 2)` | Jan, Name, Feb, Mar | `Jan` is placed once. |
| `=REORDER_COLUMN(A1:D3, 1, -4)` | Name, Jan, Feb, Mar | 1 and -4 both mean `Name`, so nothing moves. |

### Columns with the same header

Cells `A1:C3` contain:

| Group | Score | Score |
| --- | ---: | ---: |
| A | 1 | 2 |
| B | 3 | 4 |

`=REORDER_COLUMN(A1:C3, 3)` moves only the third column. The other `Score` column stays where it is, after `Group`.

| Score | Group | Score |
| ---: | --- | ---: |
| 2 | A | 1 |
| 4 | B | 3 |

### Errors

| Formula | Result | Explanation |
| --- | --- | --- |
| `=REORDER_COLUMN(A1:D3)` | `#VALUE!` | No column position is given. |
| `=REORDER_COLUMN(A1:D3, 0)` | `#VALUE!` | A position cannot be 0. |
| `=REORDER_COLUMN(A1:D3, 5)` | `#VALUE!` | `A1:D3` has only four columns. |
| `=REORDER_COLUMN(A1:D3, 2.5)` | `#VALUE!` | A position must be a whole number. |
| `=REORDER_COLUMN(A1:D3, "2")` | `#VALUE!` | A position cannot be text. |
| `=REORDER_COLUMN(A1:D3, {2,3})` | `#VALUE!` | Each position must be a separate argument. |
| `=REORDER_COLUMN(A1, 1)` | `#VALUE!` | `A1` is a single cell, not a range. |

## Design notes

- **Why positions, not names.** Columns can share a header, so the function selects by position and moves only the column you point to.
- **Why it exists.** Bringing certain columns to the left usually means adding a helper row or using the horizontal sort dialog. This function does it in one formula, and the result updates when the data change.
- **Why any number of positions.** You list as many columns as you want, in the order you want them. `CHOOSECOLS` returns only the columns you name, whereas this function keeps all the others after them.

## See also

`CHOOSECOLS`, [`UNPIVOT_TABLE`](UNPIVOT_TABLE.md)

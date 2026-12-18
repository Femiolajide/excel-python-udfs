import xloil
import pandas as pd
from xloil.pandas import PDFrame
from converters import DfWithHeader, safe_df

# ----------------
# reorder_column
# ----------------

@xloil.func(name="REORDER_COLUMN",
            help="Move the chosen columns to the front of a range, in the order given. The other columns follow in their original order",
            group="TABLE",
            args={"array": "Range to rearrange. The first row must contain the column headers",
                  "column_index": "Position of a column to bring to the front, counted from 1. Negative numbers count from the end. Add as many as you need"})
def reorder_column(array: DfWithHeader, *column_index):
    if isinstance(array, xloil.CellError):
        return xloil.CellError.VALUE
    new_col_idx = []
    # if array.empty():
        # return xloil.CellError.VALUE
    if all([isinstance(x,float)for x in column_index]):
        if all([x.is_integer() for x in column_index]):
            if 0 in column_index:
                return xloil.CellError.VALUE
            else:
                new_col_idx = [int(x) for x in column_index]
        else:
            return xloil.CellError.VALUE
    else:
        return xloil.CellError.VALUE
    if new_col_idx:
        if max([abs(x) for x in new_col_idx]) > array.shape[1]:
            return xloil.CellError.VALUE
        else:
            front_cols_idx = [x - 1 if x > 0 else x + array.shape[1] 
                    for x in new_col_idx]
            front_cols_idx = list(dict.fromkeys(front_cols_idx))
            all_col_idx = [x[0] for x in enumerate(array)]
            last_col_idx = set(all_col_idx) - set(front_cols_idx)
            last_col_idx = [*last_col_idx] # from set to list
            last_col_idx = list(sorted(last_col_idx))
            cols = front_cols_idx + last_col_idx
            return PDFrame(index=False,
                        headings=True)(safe_df(array.iloc[:,cols]))
    else:
        return xloil.CellError.VALUE


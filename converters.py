import xloil 
import pandas as pd
from xloil.pandas import PDFrame
import datetime as dt
import numpy as np

# kind of string imput I want 
@xloil.converter()
def ExcelStringType(val):    
    if val is None:
        return ""
    elif isinstance(val, xloil.ExcelArray):
        return xloil.CellError.VALUE
    elif isinstance(val, bool):
        return "TRUE" if val else "FALSE"
    elif isinstance(val, float) and val.is_integer():
        return str(int(val))
    else:
        return str(val)

# Kind of dataframe I prefer  df with headers

@xloil.converter()
def DfWithHeader(rng):
    if isinstance(rng, xloil.ExcelArray):
        data = rng.to_numpy()
        if data.size == 0:
            return xloil.CellError.VALUE
        elif all(pd.isna(v) or v == "" for v in data[0]):
            return xloil.CellError.VALUE
        elif data[0].size == 0:
            return xloil.CellError.VALUE
        elif data.shape[0] == 1:
            return pd.DataFrame(columns=data[0])
        return pd.DataFrame(data[1:],columns=data[0])
    else:
        return xloil.CellError.VALUE

# Integer input or array of integers

@ xloil.converter()
def IntOrArrayOfInt(val):
    try:
        if isinstance(val, bool):
            return xloil.CellError.VALUE
        elif isinstance(val, xloil.ExcelArray):
            out = val.to_numpy().astype(int).flatten().tolist()
            return list(dict.fromkeys(out))
        elif val is None:
            return None
        else:
            return int(float(str(val)))
    except:
        return xloil.CellError.VALUE



# sefely handling pandas 3 string datatype incompatibility

def safe_df(df:pd.DataFrame):
    import pandas as pd 
    df = df.apply(lambda x: x.astype(object)
                  if isinstance (x, pd.StringDtype)
                  else x)
    df.columns = pd.Index(df.columns,dtype=object)
    return df



@xloil.converter()
def ExcelBool(val):
    # TRUE, FALSE, 1 or 0 only
    if isinstance(val, bool):
        return val
    elif isinstance(val, float) and val in (0.0, 1.0):
        return bool(val)
    return xloil.CellError.VALUE


@xloil.converter()
def ExcelInt(val):
    # whole numbers only
    if isinstance(val, float) and val.is_integer():
        return int(val)
    return xloil.CellError.VALUE

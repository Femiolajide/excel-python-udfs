import xloil 
import re
from converters import (
    ExcelStringType,
    ExcelInt,
    ExcelBool
    )


@xloil.func(name="REGEX_REPLACE",
            group="TEXT MANIPULATION",
            args={"text": "The text you want to replace from",
                  "regex": "The Python regular expression that describes the pattern you want to replace",
                  "new_text": "The text you want to replace the pattern with",
                  "case_sensitive": "Whether the pattern is case-sensitive (TRUE/FALSE or 1/0). Default: TRUE",
                  "instance_num": "Number of replacements to make, from left to right. 0 or omitted replaces all"
                  })
def regex_replace(text: ExcelStringType,
                  regex: ExcelStringType,
                  new_text: ExcelStringType,
                  case_sensitive: ExcelBool = True,
                  instance_num: ExcelInt = 0):
    # ranges, wrong types and non-whole numbers arrive as errors from the converters
    for x in (text, regex, new_text, case_sensitive, instance_num):
        if isinstance(x, xloil.CellError):
            return xloil.CellError.VALUE
    if instance_num < 0:
        return xloil.CellError.VALUE
    flags = 0 if case_sensitive else re.IGNORECASE
    try:
        return re.sub(regex, new_text, text, count=instance_num, flags=flags)
    except re.error:
        # invalid pattern, or a group reference in new_text that does not exist
        return xloil.CellError.VALUE

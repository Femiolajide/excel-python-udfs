import xloil
from converters import ExcelStringType

BASE_URL = "https://github.com/Femiolajide/excel-python-udfs/blob/main/docs/"

# Function name
DOC_PAGES = ["TEXT_BETWEEN", "UNPIVOT_TABLE", 
             "REORDER_COLUMN", "GET_HELP_URL",
             "REGEX_REPLACE"]
DOC_URLS = {name: f"{BASE_URL}{name}.md" for name in DOC_PAGES}


@xloil.func(
    name="GET_HELP_URL",
    group="Documentation",
    help=(
        "Returns the official documentation URL for a supported "
        "Python Excel UDF. Returns #N/A if no matching function "
        "is found."
    ),
    args={
        "function_name": (
            "The name of the function whose documentation URL "
            "you want to retrieve. Not case-sensitive."
        )
    }
)
def get_help_url(function_name: ExcelStringType):
    # Cathching a range of cell 
    if isinstance(function_name, xloil.CellError):
        return xloil.CellError.VALUE
    return DOC_URLS.get(function_name.strip().upper(), xloil.CellError.NA)

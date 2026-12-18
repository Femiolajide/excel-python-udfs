import xloil
from converters import ExcelStringType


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

    doc_dict = {
        "TEXT_BETWEEN": "https://github.com/etiyeri/excel-python-udfs/blob/main/docs/TEXT_BETWEEN.md",
        "UNPIVOT_TABLE": "https://github.com/etiyeri/excel-python-udfs/blob/main/docs/UNPIVOT_TABLE.md",
        "REORDER_COLUMN": "https://github.com/etiyeri/excel-python-udfs/blob/main/docs/REORDER_COLUMN.md"
    }

    return doc_dict.get(
        function_name.strip().upper(),
        xloil.CellError.NA
    )
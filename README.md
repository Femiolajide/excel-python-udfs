# excel-python-udfs
 
Excel functions written in Python and powered by [xlOil](https://xloil.readthedocs.io), for data problems that Excel's built-in functions handle badly or not at all. Each function is documented like a native Excel function, tested on awkward inputs, and returns proper Excel errors.
 
## Why this exists
 
Excel has many built-in functions, and they handle most data tasks well. Some tasks they cannot handle. Others need so many nested functions that the formula becomes hard to write, read and check. I write my logic in Python, not VBA, so when Excel runs out of options I build the missing function in Python and call it from a cell.
 
The aim is more than cleaning, reshaping or analysing data once. It is to build reusable tools that give the same result every time, so that anyone can run them and trust the output.
 
## Where the functions come from
 
- Real problems I have faced in my own data analysis work.
- Features I wish Excel had.
- Ideas I think are useful in data analysis generally.
 
It is also practice. Each function means turning a problem into clear logic, then turning that logic into working Python.
 
## What every function includes
 
- **A documentation page** in the style of Excel's own function pages: syntax, arguments, remarks, errors and examples.
- **Defined behaviour for awkward input,** such as blanks, numbers entered as text, upper and lower case, and values out of range.
- **Excel errors, not Python errors.** Bad input returns `#N/A` or `#VALUE!`, so the result works with `IFERROR` and `IFNA`.
- **Examples that have been run in Excel,** with the results shown on the page.
- **A repeatable result.** The same input always gives the same output.
 
I explain the thinking behind individual functions in my [LinkedIn posts](https://www.linkedin.com/in/olajide-atanda-084756239).
 
## Functions
 
The [function index](docs/index.md) lists every function with a one-line description. Each function has its own page in the `docs` folder.
 
## Requirements
 
- Microsoft Excel for Windows
- Python, earlier than 3.15. xlOil does not support Python 3.15 or later yet.
- xlOil, and the other Python packages listed in `requirements.txt`
 
## Installation
 
1. Download or clone this repository.
2. In your Python environment, install the packages:
 
   ```
   pip install -r requirements.txt
   ```
 
3. If the xlOil add-in is not yet installed in Excel, install it from the same environment. See the [xlOil documentation](https://xloil.readthedocs.io) for the details.
4. Open Excel and go to the **xlOil Py** ribbon. If you have more than one Python installation, select the environment where you installed the packages.
5. Paste the full path of the folder you downloaded into **Search Path**.
6. Add `loader` to **Load Modules**. If the box already has entries, separate them with a comma and no spaces.
 
All the functions in this repository are then loaded into Excel.
 
### Function pop-ups (optional)
 
To see a pop-up with each function's description and arguments as you type, install the Excel-DNA IntelliSense add-in:
 
1. Download the file for your Excel from the [Excel-DNA IntelliSense releases page](https://github.com/Excel-DNA/IntelliSense/releases): `ExcelDna.IntelliSense64.xll` for 64-bit Excel, or `ExcelDna.IntelliSense.xll` for 32-bit Excel.
2. In Excel, select **File**, then **Options**, then **Add-ins**. Next to **Manage**, choose **Excel Add-ins**, select **Go**, then **Browse**, and pick the file.
 
## Using a function
 
After installation, the functions appear in Excel's function list under their group name, and you use them like any other function. Open the function's page in `docs` for its syntax and examples.
 
### Links to the online documentation
 
xlOil cannot yet attach an online documentation link to a function, as native Excel functions have. So this repository includes a function that returns the link to a function's documentation page. Give it the function name as text:
 
```
=GET_HELP_URL("TEXT_BETWEEN")
```
 
To make the link clickable, wrap it in Excel's `HYPERLINK` function:
 
```
=HYPERLINK(GET_HELP_URL("TEXT_BETWEEN"), "Documentation")
```
 
The name is not case-sensitive. A name that is not one of the functions in this repository returns `#N/A`. See the [`GET_HELP_URL` page](docs/GET_HELP_URL.md).
 
## Repository layout
 
```
excel-python-udfs/
├── docs/               the function index and one page per function
├── online_docs/        the function that returns documentation links
├── table/              functions that work on tables
├── text/               text functions
├── converters.py       converters shared by the functions
├── loader.py           loads the function modules into Excel
├── requirements.txt    the Python packages to install
└── README.md
```
 
## Feedback
 
If a function gives a result you did not expect, please open an issue with the formula, the input and the result you expected. You can also reach out to me on [LinkedIn](https://www.linkedin.com/in/olajide-atanda-084756239).
 
## About
 
- [LinkedIn](https://www.linkedin.com/in/olajide-atanda-084756239)
 
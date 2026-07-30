# Flo export converter

Turns a Flo data export (a JSON file) into simple tables you can open in Excel or LibreOffice.

## Step 1: Get your Flo export

Follow the [Flo guide](../../guides/apps/flo.md). In short: request your data from inside the Flo app (menu, then Help, then Contact us) or by email to Flo support. Flo sends a JSON file, often password protected in a ZIP, with the password in a separate email.

If the file arrives in a password protected ZIP, unpack it first with the password from Flo's second email, so that you have the plain `.json` file.

## Step 2: Run the converter

Open a terminal in this folder and run:

```
python3 convert_flo.py path/to/your-flo-export.json
```

On Windows, `python` may work instead of `python3`.

The script also accepts an unprotected ZIP file directly and finds the JSON inside it:

```
python3 convert_flo.py path/to/your-flo-export.zip
```

By default the results are written to a folder called `flo_converted` next to your export file. You can choose a different output folder with `-o`:

```
python3 convert_flo.py your-flo-export.json -o my-output-folder
```

## What you get

- `events.csv`: every entry you ever logged, one per row, with the columns `date`, `category`, `event`, `value`. Open it in Excel or LibreOffice and sort or filter as you like.
- `cycles.csv`: one row per menstrual cycle with start date, end date, period length, and cycle length, when the export contains cycle records.
- `summary.txt`: a short overview of what was found, including the date range and the number of entries per category.

## Try it out

A small sample file with made-up data is included, so you can test the converter before your real export arrives:

```
python3 convert_flo.py sample/flo_export_sample.json
```

## Notes

- The script runs entirely on your computer. Your data is never uploaded anywhere.
- Flo's export format is not officially documented and can change. The script first looks for the known structure and falls back to a generic scan for dated entries, so it produces useful output even if the format shifts. If it does not work with your export, please open an issue (do not attach your real data, describe the structure instead).

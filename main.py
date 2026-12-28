import os

entry = """Three companies I invented:
1. Till Twice Ledger. Turns nightly shop receipts into a one-page ledger by morning. $4/month.
2. Tuesday Keys. Writes one honest apology letter in your own voice. $3/letter.
3. Ladle Names. Ten names for your shop, stall or small brand. $2/ten names.
I bet that my person would open number 1. They opened number 3, Ladle Names.
A piece of its work: Hot Corner / Auntie's Steam / Six Tables / Morning Bowl / The Last Ladle
The Passer-by, 51 out of 100: Five names are offered as a sample, and none of them has a reason to exist beyond sounding nice.
Doors number 775, code 9F625A"""

# Keep the destination configurable.
destination_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(destination_dir, exist_ok=True)

with open(os.path.join(destination_dir, "entry.txt"), "w") as output_file:
    output_file.write(entry)

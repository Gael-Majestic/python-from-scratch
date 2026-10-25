# Lecture 4 - a receipt with neatly aligned columns, using f-string format specifications.
# Run:  python lectures/04-strings/examples/receipt.py

VAT_RATE = 0.15
WIDTH = 40

items = [("Bread", 2, 18.99), ("Milk 2L", 1, 32.5), ("Coffee beans", 1, 159.0), ("Apples (kg)", 3, 27.25)]

print("CORNER SHOP".center(WIDTH))
print("25 October 2026".center(WIDTH))
print("=" * WIDTH)
print(f"{'Item':<18}{'Qty':>4}{'Price':>9}{'Total':>9}")
print("-" * WIDTH)
subtotal = 0.0
for name, quantity, price in items:
    line_total = quantity * price
    subtotal += line_total
    print(f"{name:<18}{quantity:>4}{price:>9.2f}{line_total:>9.2f}")
print("-" * WIDTH)
vat = subtotal * VAT_RATE / (1 + VAT_RATE)  # prices include VAT; this is the VAT part
print(f"{'Total (incl. VAT)':<31}{subtotal:>9.2f}")
print(f"{'of which VAT at ' + format(VAT_RATE, '.0%'):<31}{vat:>9.2f}")
print("=" * WIDTH)
print(f"{'Thank you!':^{WIDTH}}")

print("\nFormat specifications used above:")
print(f"  {'<18'!r:>8}  left-align in 18 characters  -> [{'Bread':<18}]")
print(f"  {'>9.2f'!r:>8}  right-align, 2 decimals      -> [{18.99:>9.2f}]")
print(f"  {'^10'!r:>8}  centre in 10 characters      -> [{'hi':^10}]")
print(f"  {',.2f'!r:>8}  thousands separator          -> [{1234567.891:,.2f}]")
print(f"  {'.0%'!r:>8}  percentage                   -> [{0.15:.0%}]")

assert round(subtotal, 2) == 311.23  # 37.98 + 32.50 + 159.00 + 81.75
assert f"{1234567.891:,.2f}" == "1,234,567.89" and f"{'Bread':<8}|" == "Bread   |"

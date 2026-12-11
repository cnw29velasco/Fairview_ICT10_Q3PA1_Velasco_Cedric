# receipt
from pyscript import display, document

def calculating(e):
    document.getElementById('result').innerHTML = " " # used to cleaR the next result
    order = float(document.getElementById('order').value)
    finalprice = float(order + (order * 0.12)) #calcutions
    amount = int(document.getElementById('amount').value)

    display(f'Subtotal = {order} || VAT = {order * 0.12} || Price including VAT = {finalprice} || amount = {amount}', target = 'result' ) #displays the Subtotal, VAT, and the subtotal including the VAT

    if finalprice < 200.00:
        display(f'You will get a 10% discount for your order of {amount} drinks. The total price will be {finalprice * amount * 0.9:.2f}', target = 'result')

    if finalprice < 100.00:
        display(f'You will get a 5% discount for your order of {amount} drinks. The final price will be {finalprice * amount * 0.95:.2f}', target = 'result')

try:
    amount = int(document.getElementById('amount').value)

except ValueError:
    amount = 0

    if amount < 1:
        display("Type in a valid amount", target = 'result')

    if amount == 0:
        display(" ", target = 'result')




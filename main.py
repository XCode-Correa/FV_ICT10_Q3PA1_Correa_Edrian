from pyscript import document

def calculate_total(event):
    # Get the element where the output will be displayed
    result_box = document.querySelector("#announce_result")

    try:
        # Get values from inputs and convert them to float and int
        price = float(document.querySelector("#item_price").value)
        quantity = int(document.querySelector("#item_qty").value)

        # Check if quantity is 0 or less
        if quantity <= 0:
            result_box.innerText = "Quantity must be at least 1."
            return

        # Calculate initial total
        total = price * quantity

        # Apply discounts based on the total amount
        if total >= 200:
            total = total * 0.90  # 10% discount
        elif total >= 100:
            total = total * 0.95  # 5% discount

        # Round the final total to 2 decimal places and display it
        final_total = round(total, 2)
        result_box.innerText = f"Final Total: ₱{final_total}"

    except ValueError:
        # Handle inputs that cannot be converted to numbers
        result_box.innerText = "Please enter numbers only."
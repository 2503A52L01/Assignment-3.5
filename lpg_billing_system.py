def get_user_input():
    """
    Get user input for cylinder type, number of cylinders, and subsidy amount.
    
    Returns:
        tuple: Cylinder type (str), number of cylinders (int), subsidy amount (float)
    """
    cylinder_type = input("Enter Cylinder Type (Domestic 14.2 kg / Domestic 5 kg / Commercial 19 kg / Commercial 47.5 kg): ")
    num_cylinders = int(input("Enter Number of Cylinders Booked: "))
    subsidy = 0.0
    
    if "Domestic" in cylinder_type:
        subsidy = float(input("Enter Subsidy Amount: "))
    
    return cylinder_type, num_cylinders, subsidy


def calculate_delivery_charges(num_cylinders):
    """
    Calculate delivery charges based on number of cylinders.
    Delivery charges range from ₹10 to ₹50.
    
    Args:
        num_cylinders (int): Number of cylinders booked
        
    Returns:
        float: Delivery charges
    """
    # Base delivery charge is ₹10, plus ₹5 per cylinder up to maximum of ₹50
    delivery_charge = 10 + (num_cylinders * 5)
    return min(delivery_charge, 50.0)  # Cap at ₹50


def calculate_bill(cylinder_type, num_cylinders, subsidy):
    """
    Calculate the total bill amount based on inputs.
    
    Args:
        cylinder_type (str): Type of cylinder
        num_cylinders (int): Number of cylinders booked
        subsidy (float): Subsidy amount (if applicable)
        
    Returns:
        dict: Itemized bill details
    """
    price_list = {
        "Domestic 14.2 kg": 905.00,
        "Domestic 5 kg": 335.50,
        "Commercial 19 kg": 1886.50,
        "Commercial 47.5 kg": 4712.00
    }
    
    price_per_cylinder = price_list.get(cylinder_type, 0)
    delivery_charges = calculate_delivery_charges(num_cylinders)
    
    total_bill = (price_per_cylinder * num_cylinders) - subsidy + delivery_charges
    
    return {
        "Cylinder Type": cylinder_type,
        "Number of Cylinders": num_cylinders,
        "Base Amount": price_per_cylinder * num_cylinders,
        "Subsidy": subsidy,
        "Delivery Charges": delivery_charges,
        "Total Bill Amount": total_bill
    }


def display_bill(bill_details):
    """
    Display the itemized bill.
    
    Args:
        bill_details (dict): Bill details to display
    """
    print("\n--- Itemized Bill ---")
    for key, value in bill_details.items():
        if isinstance(value, (int, float)):
            print(f"{key}: ₹{value:.2f}")
        else:
            print(f"{key}: {value}")


def main():
    cylinder_type, num_cylinders, subsidy = get_user_input()
    bill_details = calculate_bill(cylinder_type, num_cylinders, subsidy)
    display_bill(bill_details)


if __name__ == "__main__":
    main()

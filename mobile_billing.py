def get_user_input():
    """
    Get user input for data consumption, plan type, and additional services.
    
    Returns:
        tuple: Data consumed (float), plan type (str), additional services (list)
    """
    data_consumed = float(input("Enter data consumed (in GB): "))
    plan_type = input("Enter plan type (Prepaid/Postpaid): ").strip().lower()
    additional_services = input("Enter additional services used (comma-separated): ").strip().split(',')
    
    return data_consumed, plan_type, [service.strip() for service in additional_services]


def calculate_data_charges(data_consumed, plan_type):
    """
    Calculate data charges based on data consumed and plan type.
    
    Args:
        data_consumed (float): Data consumed in GB
        plan_type (str): Type of plan (Prepaid/Postpaid)
        
    Returns:
        float: Data charges
    """
    if plan_type == 'prepaid':
        rate_per_gb = 10  # ₹10 per GB
    elif plan_type == 'postpaid':
        rate_per_gb = 8   # ₹8 per GB
    else:
        raise ValueError("Invalid plan type. Please enter 'Prepaid' or 'Postpaid'.")
    
    return data_consumed * rate_per_gb


def calculate_value_added_charges(services):
    """
    Calculate value-added charges based on additional services used.
    
    Args:
        services (list): List of additional services used
        
    Returns:
        float: Value-added charges
    """
    charges = {
        'caller tune': 30,
        'ott subscription': 100
    }
    
    total_vc = 0
    for service in services:
        total_vc += charges.get(service.lower(), 0)  # Default to 0 if service not found
    
    return total_vc


def calculate_tax(total_bill):
    """
    Calculate tax on the total bill.
    
    Args:
        total_bill (float): Total bill amount
        
    Returns:
        float: Tax amount
    """
    tax_rate = 0.18  # 18% GST
    return total_bill * tax_rate


def main():
    data_consumed, plan_type, additional_services = get_user_input()
    
    dc = calculate_data_charges(data_consumed, plan_type)
    vc = calculate_value_added_charges(additional_services)
    total_bill = dc + vc
    tax = calculate_tax(total_bill)
    
    final_amount = total_bill + tax
    
    print(f"\nData Charges (DC): ₹{dc:.2f}")
    print(f"Value-added Charges (VC): ₹{vc:.2f}")
    print(f"Tax: ₹{tax:.2f}")
    print(f"Total Amount Due: ₹{final_amount:.2f}")


if __name__ == "__main__":
    main()

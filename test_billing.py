from mobile_billing import calculate_data_charges, calculate_value_added_charges, calculate_tax

# Test cases
def test_billing_functions():
    print("Testing Mobile Billing Functions")
    print("=" * 40)
    
    # Test 1: Prepaid plan with 5GB data and additional services
    print("Test 1: Prepaid plan, 5GB data, caller tune + OTT subscription")
    dc = calculate_data_charges(5, 'prepaid')
    vc = calculate_value_added_charges(['caller tune', 'ott subscription'])
    total_bill = dc + vc
    tax = calculate_tax(total_bill)
    final_amount = total_bill + tax
    
    print(f"Data Charges: ₹{dc:.2f}")
    print(f"Value-added Charges: ₹{vc:.2f}")
    print(f"Tax: ₹{tax:.2f}")
    print(f"Total Amount Due: ₹{final_amount:.2f}")
    print()
    
    # Test 2: Postpaid plan with 10GB data and no additional services
    print("Test 2: Postpaid plan, 10GB data, no additional services")
    dc = calculate_data_charges(10, 'postpaid')
    vc = calculate_value_added_charges([])
    total_bill = dc + vc
    tax = calculate_tax(total_bill)
    final_amount = total_bill + tax
    
    print(f"Data Charges: ₹{dc:.2f}")
    print(f"Value-added Charges: ₹{vc:.2f}")
    print(f"Tax: ₹{tax:.2f}")
    print(f"Total Amount Due: ₹{final_amount:.2f}")
    print()
    
    # Test 3: Prepaid plan with 2.5GB data and only caller tune
    print("Test 3: Prepaid plan, 2.5GB data, caller tune only")
    dc = calculate_data_charges(2.5, 'prepaid')
    vc = calculate_value_added_charges(['caller tune'])
    total_bill = dc + vc
    tax = calculate_tax(total_bill)
    final_amount = total_bill + tax
    
    print(f"Data Charges: ₹{dc:.2f}")
    print(f"Value-added Charges: ₹{vc:.2f}")
    print(f"Tax: ₹{tax:.2f}")
    print(f"Total Amount Due: ₹{final_amount:.2f}")

if __name__ == "__main__":
    test_billing_functions()

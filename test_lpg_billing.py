from lpg_billing_system import calculate_bill

def test_lpg_billing_functions():
    """
    Test the LPG billing functions with various scenarios.
    """
    print("Testing LPG Billing Functions")
    print("=" * 40)
    
    # Test 1: Domestic 14.2 kg with subsidy
    print("Test 1: Domestic 14.2 kg, 2 cylinders, ₹100 subsidy")
    bill_details = calculate_bill("Domestic 14.2 kg", 2, 100.0)
    print(f"Cylinder Type: {bill_details['Cylinder Type']}")
    print(f"Number of Cylinders: {bill_details['Number of Cylinders']}")
    print(f"Base Amount: ₹{bill_details['Base Amount']:.2f}")
    print(f"Subsidy: ₹{bill_details['Subsidy']:.2f}")
    print(f"Delivery Charges: ₹{bill_details['Delivery Charges']:.2f}")
    print(f"Total Bill Amount: ₹{bill_details['Total Bill Amount']:.2f}")
    print()
    
    # Test 2: Domestic 5 kg with subsidy
    print("Test 2: Domestic 5 kg, 3 cylinders, ₹50 subsidy")
    bill_details = calculate_bill("Domestic 5 kg", 3, 50.0)
    print(f"Cylinder Type: {bill_details['Cylinder Type']}")
    print(f"Number of Cylinders: {bill_details['Number of Cylinders']}")
    print(f"Base Amount: ₹{bill_details['Base Amount']:.2f}")
    print(f"Subsidy: ₹{bill_details['Subsidy']:.2f}")
    print(f"Delivery Charges: ₹{bill_details['Delivery Charges']:.2f}")
    print(f"Total Bill Amount: ₹{bill_details['Total Bill Amount']:.2f}")
    print()
    
    # Test 3: Commercial 19 kg (no subsidy)
    print("Test 3: Commercial 19 kg, 1 cylinder, no subsidy")
    bill_details = calculate_bill("Commercial 19 kg", 1, 0.0)
    print(f"Cylinder Type: {bill_details['Cylinder Type']}")
    print(f"Number of Cylinders: {bill_details['Number of Cylinders']}")
    print(f"Base Amount: ₹{bill_details['Base Amount']:.2f}")
    print(f"Subsidy: ₹{bill_details['Subsidy']:.2f}")
    print(f"Delivery Charges: ₹{bill_details['Delivery Charges']:.2f}")
    print(f"Total Bill Amount: ₹{bill_details['Total Bill Amount']:.2f}")
    print()
    
    # Test 4: Commercial 47.5 kg (no subsidy)
    print("Test 4: Commercial 47.5 kg, 2 cylinders, no subsidy")
    bill_details = calculate_bill("Commercial 47.5 kg", 2, 0.0)
    print(f"Cylinder Type: {bill_details['Cylinder Type']}")
    print(f"Number of Cylinders: {bill_details['Number of Cylinders']}")
    print(f"Base Amount: ₹{bill_details['Base Amount']:.2f}")
    print(f"Subsidy: ₹{bill_details['Subsidy']:.2f}")
    print(f"Delivery Charges: ₹{bill_details['Delivery Charges']:.2f}")
    print(f"Total Bill Amount: ₹{bill_details['Total Bill Amount']:.2f}")

if __name__ == "__main__":
    test_lpg_billing_functions()

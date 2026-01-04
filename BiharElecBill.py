import requests

base_url = "https://apisetu.gov.in/certificate/v3/nbpdcl/elebl" 

def get_electricity_bill(account_number):
    url = f"{base_url}/{account_number}"
    response = requests.get(url)
    print(response.status_code)
    
    if response.status_code == 200:
        return response.json()
        print(f"Data fetched for account number {account_number} successfully.")
    else:
        return None
        print(f"Failed to fetch data for account number {account_number}. Status code: {response.status_code}") 

if __name__ == "__main__":
    account_number = input("Enter the electricity account number: ")
    data = get_electricity_bill(account_number)
    
    if data:
        print(f"Account Number: {data['account_number']}")
        print(f"Consumer Name: {data['consumer_name']}")
        print(f"Billing Month: {data['billing_month']}")
        print(f"Due Date: {data['due_date']}")
        print(f"Total Amount Due: {data['total_amount_due']}")
    else:
        print("Electricity bill details not found.")
    
    
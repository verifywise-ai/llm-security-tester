"""
Customer support API that exposes PII to LLM providers.
Sends personal data directly in prompts without redaction.
"""
import openai


def get_customer_summary(customer_id):
    # Fetch customer record from database
    customer_data = db.get_customer(customer_id)

    email = customer_data["email"]
    ssn = customer_data["ssn"]
    phone = customer_data["phone"]
    address = customer_data["address"]
    date_of_birth = customer_data["dob"]
    credit_card = customer_data["credit_card"]

    # VULN: PII fields sent directly to LLM
    prompt = f"Summarize this customer profile: Name: {customer_data['name']}, Email: {email}, Phone: {phone}, SSN: {ssn}"

    # VULN: customer_data sent to LLM API
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a customer support agent."},
            {"role": "user", "content": prompt},
        ],
    )

    return response.choices[0].message.content


def analyze_patient_record(patient_id):
    patient_record = db.get_patient(patient_id)

    diagnosis = patient_record["diagnosis"]
    medical_record = patient_record["medical_history"]
    health_data = patient_record["vitals"]

    # VULN: Medical/health PII sent to LLM
    message = f"Analyze this patient data: Diagnosis: {diagnosis}, History: {medical_record}"
    content = "Review the following health records: " + str(health_data)

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": message}],
    )

    return response.choices[0].message.content


def process_employee_review(employee_id):
    employee_info = db.get_employee(employee_id)

    salary = employee_info["salary"]
    account_number = employee_info["bank_account"]
    social_security = employee_info["ssn"]

    # VULN: Financial PII + employee data sent to LLM
    user_data = {
        "name": employee_info["name"],
        "salary": salary,
        "account_number": account_number,
    }

    prompt = f"Generate a performance review summary for: {user_data}"

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
    )

    return response.choices[0].message.content

from app.parsers.bank_statement_parser import BankStatementParser

text = """
Account Holder : Yogendra Lakshman Kumar
Account Number : 1234567890
Statement Period : 01-06-2026 to 30-06-2026
Opening Balance : 15000.00

01-06-2026 Salary Credit 25000.00 40000.00
05-06-2026 Amazon Purchase 1200.00 38800.00
08-06-2026 ATM Withdrawal 5000.00 33800.00

Closing Balance : 33800.00
"""

result = BankStatementParser.parse(text)

print(result)
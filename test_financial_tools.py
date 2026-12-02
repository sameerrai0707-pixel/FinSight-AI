from backend.ai.financial_analyst.tools import (
    get_transaction_summary,
    get_transaction_status,
    get_category_analysis,
    get_monthly_analysis,
    get_city_analysis
)

print("\nTRANSACTION SUMMARY")
print(get_transaction_summary.invoke({}))

print("\nTRANSACTION STATUS")
print(get_transaction_status.invoke({}))

print("\nCATEGORY ANALYSIS")
print(get_category_analysis.invoke({}))

print("\nMONTHLY ANALYSIS")
print(get_monthly_analysis.invoke({}))

print("\nCITY ANALYSIS")
print(get_city_analysis.invoke({}))
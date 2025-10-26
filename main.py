from analyzer import calculate_demographic_data
from test import test_calculate
result = calculate_demographic_data()
for key, value in result.items():
    print(f"{key}: {value}")


test_calculate()
def extract_rates(payload):
    result = []
    valute = payload["Valute"]
    for code, info in payload['Valute'].items():
        value = info['Value']
        if isinstance(value, (int, float)):
            result.append({"currency": code, "value": value}) 
    # Пройди циклом for code, info in valute.items():
    # Достань value = info["Value"]
    # Если isinstance(value, (int, float)):
    # добавь в result словарь {"currency": code, "value": value}
    return result


payload = {
    "Date": "2026-12-26",
    "Valute": {
        "USD": {"CharCode": "USD", "Value": 79.5},
        "EUR": {"CharCode": "EUR", "Value": "битое"},
    },
}

print(extract_rates(payload))
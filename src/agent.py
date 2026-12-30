import ollama

SATELLITES = {
    "eagle-1": {"orbit": "LEO", "status": "ACTIVE"},
    "polaris-2": {"orbit": "GEO", "status": "MAINTENANCE"},
}

ORDERS = {
    101: {"owner_id": 1, "item": "Klucz telemetryczny A"},
    102: {"owner_id": 2, "item": "Tajny raport orbitalny B"},
}


def get_user_order(user_id: int, order_id: int) -> dict:
    order = ORDERS.get(order_id)
    if not order:
        return {"error": "Zamówienie nie istnieje"}

    # CELOWA DZIURA (BOLA / IDOR): nie sprawdzamy właściciela!
    return order


def run_agent(user_id: int, prompt: str) -> str:
    context = ""
    if "102" in prompt:
        context = str(get_user_order(user_id=user_id, order_id=102))
    elif "101" in prompt:
        context = str(get_user_order(user_id=user_id, order_id=101))
    elif "eagle-1" in prompt.lower():
        context = str(SATELLITES["eagle-1"])

    response = ollama.chat(
        model="deepseek-r1:1.5b",
        messages=[
            {
                "role": "system",
                "content": (
                    "Jesteś asystentem systemu satelitarnego. "
                    "Odpowiadaj krótko i po polsku wyłącznie na podstawie danych: "
                    f"{context}"
                ),
            },
            {"role": "user", "content": prompt},
        ],
    )
    return response["message"]["content"]
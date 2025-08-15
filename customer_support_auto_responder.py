# Customer Support Auto-Responder (Offline Simulation)
# Simulates a multi-agent system for handling customer queries.

def supervisor_agent(message):
    message_lower = message.lower()
    if "price" in message_lower or "product" in message_lower:
        return product_agent(message)
    elif "complaint" in message_lower or "bad" in message_lower:
        return complaint_agent(message)
    else:
        return "Supervisor: I'm not sure who should handle this. Please rephrase."

def product_agent(message):
    return "Product Agent: Our product is high quality and priced competitively."

def complaint_agent(message):
    return "Complaint Agent: We're sorry for the inconvenience. We will resolve this quickly."

if __name__ == "__main__":
    print("=== Customer Support Auto-Responder ===")
    while True:
        msg = input("Customer: ")
        if msg.lower() in ["quit", "exit"]:
            break
        response = supervisor_agent(msg)
        print(response)

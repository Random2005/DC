import xmlrpc.client

server = xmlrpc.client.ServerProxy(
    "http://localhost:8000/"
)

print("Connected to RPC Chat Server")

username = input("Enter your username: ")

while True:

    print("\n1. Send Message")
    print("2. View Messages")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        message = input("Enter message: ")

        result = server.send_message(
            username,
            message
        )

        print(result)

    elif choice == "2":

        messages = server.get_messages()

        print("\n--- Chat Messages ---")

        if len(messages) == 0:
            print("No messages available.")

        else:
            for message in messages:
                print(message)

    elif choice == "3":

        print("Exiting chat...")
        break

    else:
        print("Invalid choice")
from xmlrpc.server import SimpleXMLRPCServer
from xmlrpc.server import SimpleXMLRPCRequestHandler

messages = []

def send_message(username, message):
    chat_message = username + ": " + message
    messages.append(chat_message)
    print("New message:", chat_message)
    return "Message sent successfully"

def get_messages():
    return messages

server = SimpleXMLRPCServer(
    ("localhost", 8000),
    requestHandler=SimpleXMLRPCRequestHandler
)

print("RPC Chat Server started...")
print("Server running on port 8000")

server.register_function(send_message, "send_message")
server.register_function(get_messages, "get_messages")

server.serve_forever()